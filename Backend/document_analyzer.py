import ollama
import PyPDF2    
import io

document_text = ""  # Shared global variable

def analyze_document(file_name, content):
    global document_text
    ext = file_name.split('.')[-1].lower()

    if ext == "pdf":
        reader = PyPDF2.PdfReader(io.BytesIO(content))
        document_text = "\n".join(page.extract_text() for page in reader.pages if page.extract_text())
    elif ext == "txt":
        document_text = content.decode("utf-8")
    else:
        return "Unsupported file type."

    return f"Document '{file_name}' processed successfully."

def ask_question(question: str):
    if not document_text:
        return "No document uploaded."

    prompt = f"Based on the following document, answer the question:\n\nDocument:\n{document_text}\n\nQuestion: {question}\nAnswer:"
    try:
        response = ollama.chat(
            model="gemma2:2b",
            messages=[{"role": "user", "content": prompt}]
        )
        return response['message']['content']
    except Exception as e:
        return f"Ollama error: {str(e)}"
