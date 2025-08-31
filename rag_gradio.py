import os
import gradio as gr
from dotenv import load_dotenv
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma
from langchain.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA

# --- Variables globales y configuración (se ejecutan solo una vez) ---
load_dotenv()
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("La variable de entorno OPENAI_API_KEY no está configurada.")

# Carga y procesa el documento al inicio para no repetirlo
try:
    file_path = "documento.pdf"
    loader = PyPDFLoader(file_path)
    documents = loader.load()
    print(f"Documento '{file_path}' cargado con éxito. Número de páginas: {len(documents)}")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    chunks = text_splitter.split_documents(documents)
    print(f"El documento se ha dividido en {len(chunks)} fragmentos.")

    print("Creando embeddings y guardando en ChromaDB...")
    embeddings = OpenAIEmbeddings()
    vectorstore = Chroma.from_documents(chunks, embeddings)
    print("Embeddings creados y almacenados en ChromaDB.")

    # Configuración de la cadena RAG
    llm = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0.5)
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True
    )
    print("Sistema RAG inicializado. ¡Listo para recibir preguntas!")

except FileNotFoundError:
    print(f"Error: El archivo '{file_path}' no se encuentra. Asegúrate de que está en el mismo directorio.")
    exit()

# --- Función de inferencia para Gradio ---
def generate_response(query):
    """
    Función que toma una pregunta del usuario y devuelve una respuesta generada por la cadena RAG.
    Se conecta directamente con la interfaz de Gradio.
    """
    if not query:
        return "Por favor, ingresa una pregunta."
    
    try:
        result = qa_chain({"query": query})
        response = result["result"]
        # Puedes añadir la fuente para mostrar de dónde viene la respuesta
        # sources = [doc.metadata.get('page') for doc in result["source_documents"]]
        # return f"Respuesta: {response}\n\nFuentes: Páginas {', '.join(map(str, sorted(list(set(sources))))) if sources else 'N/A'}"
        return response
    except Exception as e:
        return f"Ocurrió un error al procesar la pregunta: {e}"

# --- Construir la interfaz de Gradio ---
# El "Interface" es el componente principal de Gradio.
# 'fn' es la función de Python que se ejecuta.
# 'inputs' define el tipo de entrada (un cuadro de texto en este caso).
# 'outputs' define el tipo de salida (otro cuadro de texto).
# El título y la descripción ayudan a explicar el propósito de la app.
iface = gr.Interface(
    fn=generate_response,
    inputs=gr.Textbox(lines=3, label="Tu pregunta sobre el documento"),
    outputs=gr.Textbox(label="Respuesta del LLM"),
    title="🤖 Sistema RAG con Gradio",
    description="Pregúntale a tu documento PDF y obtén respuestas contextualizadas.",
    theme="huggingface" # Un tema visual para la interfaz
)

# Iniciar la interfaz
iface.launch()