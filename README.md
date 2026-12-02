# AI Document Analyzer

A document-question-answering demo with a **FastAPI backend** and a **Streamlit frontend**. The backend analyzes uploaded documents with a locally running Ollama model (`gemma2:2b`), then lets you chat about the document.

## Features

- Upload a document in the Streamlit app and ask questions about its contents.
- The analyzer supports **PDF and TXT files only**. Although the frontend may list DOCX, DOCX files are not supported by the analyzer.
- Uses Ollama locally with the `gemma2:2b` model.

## Prerequisites

- Python 3.9 or newer
- [Ollama](https://ollama.com/) installed and running locally

## Setup

From the repository root, install the Python packages:

```bash
pip install fastapi uvicorn python-multipart ollama PyPDF2 streamlit requests
```

Install and prepare the local model:

```bash
ollama pull gemma2:2b
```

## Run the application

Start the API in a terminal:

```bash
cd Backend
uvicorn main:app --reload
```

The API is available at <http://localhost:8000>.

In a second terminal, from the repository root, start the UI:

```bash
streamlit run Frontend/app.py
```

Open the local URL printed by Streamlit, upload a PDF or TXT file, and use the chat interface to ask questions about it. Keep Ollama running while using the app.

## Project layout

```text
Backend/
  main.py                 FastAPI application and API endpoints
  document_analyzer.py    Document parsing and analysis
Frontend/
  app.py                   Streamlit user interface
```

## Limitations

Documents are stored in memory, so they are not persistent and may be lost when the backend restarts. This is a demo, not production-ready: it has no authentication and uses permissive CORS. Do not expose it publicly or use it for sensitive documents without adding appropriate safeguards.
