import streamlit as st 
import requests

st.title("AI Document Analyzer")

# Upload section
uploaded_file = st.file_uploader("Upload a document", type=["pdf", "docx", "txt"])
if uploaded_file is not None:
    with st.spinner("Uploading and analyzing..."):
        response = requests.post(
            "http://localhost:8000/analyze/",
            files={"file": (uploaded_file.name, uploaded_file.read())}
        )
        st.success(response.json()["result"]["message"])

# QnA section
question = st.text_input("Ask a question based on the document")
if question:
    with st.spinner("Thinking..."):
        response = requests.post(
            "http://localhost:8000/chat/",
            data={"question": question}
        )
        try:
            result_json = response.json()
            if "answer" in result_json:
                st.write("Answer:", result_json["answer"])
            else:
                st.warning("No answer returned from the backend.")
                st.write("Full response:", result_json)
        except Exception as e:
            st.error(f"Error parsing response: {e}")
            st.write("Raw response:", response.text)
