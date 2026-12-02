from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime
from document_analyzer import analyze_document, document_text, ask_question


app = FastAPI()

# Allow frontend (Streamlit) CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to AI Document Analyzer Backend!"}

@app.post("/analyze/")
async def analyze(file: UploadFile = File(...)):
    content = await file.read()
    result = analyze_document(file.filename, content)
    return {"result": {"message": result}}

@app.post("/ask/")
async def ask(question: str = Form(...)):
    response = ask_question(question)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    insert_chat_history(question, response, timestamp)
    return {"answer": response}

@app.post("/chat/")
async def chat_with_doc(question: str = Form(...)):
    try:
        answer = ask_question(question)
        return {"answer": answer}
    except Exception as e:
        return {"answer": f"Error: {str(e)}"}

@app.get("/history/")
def get_history():
    try:
        history = fetch_chat_history()
        return {"chat_history": history}
    except Exception as e:
        return {"error": str(e)}
