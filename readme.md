# 📄 Sistema de Generación Aumentada por Recuperación (RAG)

Un proyecto sencillo y funcional para experimentar con la arquitectura RAG (Retrieval-Augmented Generation) utilizando **LangChain**, **OpenAI** y **ChromaDB**. Este sistema permite hacer preguntas a un documento PDF y obtener respuestas basadas en su contenido.

## 🚀 ¿Qué es un sistema RAG?

La Generación Aumentada por Recuperación (RAG) es una técnica que combina la potencia de los Modelos de Lenguaje Grandes (LLMs) con información externa. En lugar de que el LLM responda solo con la información con la que fue entrenado, un sistema RAG primero "recupera" documentos relevantes y luego usa esa información para generar una respuesta más precisa y contextualizada.

## ✨ Características

- **Carga de Documentos:** Lee archivos PDF y los procesa.
- **División Inteligente:** Divide el documento en fragmentos (chunks) para un procesamiento eficiente.
- **Creación de Embeddings:** Convierte el texto en vectores numéricos usando el modelo de embeddings de OpenAI.
- **Base de Datos Vectorial:** Almacena los embeddings en una base de datos local y ligera, **ChromaDB**.
- **Generación de Respuestas:** Utiliza un LLM (gpt-3.5-turbo) para generar respuestas coherentes a partir de la información recuperada.

## ⚙️ Requisitos

Asegúrate de tener **Python 3.9+** instalado en tu sistema.

## 📦 Instalación

1.  **Clona el repositorio:**
    ```bash
    git clone [https://github.com/nicorl/Basic-RAG.git](https://github.com/nicorl/Basic-RAG.git)
    cd Basic-RAG
    ```

2.  **Crea un entorno virtual (recomendado):**
    ```bash
    python -m venv venv
    source venv/bin/activate
    ```

3.  **Instala las dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

## 🔑 Configuración de la API

1.  Obtén tu clave de API de OpenAI en [platform.openai.com](https://platform.openai.com/).
2.  Crea un archivo llamado `.env` en el directorio raíz del proyecto.
3.  Añade tu clave en este archivo de la siguiente manera:
    ```env
    OPENAI_API_KEY="tu_clave_de_api_aqui"
    ```

## 🚀 Uso

1.  Coloca el documento PDF que quieres consultar en el directorio raíz del proyecto y renómbralo a `documento.pdf`.
2.  Ejecuta el script principal:
    ```bash
    python rag_gradio.py
    ```
3.  El programa cargará, procesará y creará la base de datos de tu documento. Una vez listo, te pedirá que ingreses una pregunta.
4.  Escribe tu pregunta y presiona Enter. Escribe `salir` para terminar el programa.


---
