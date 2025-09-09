import gradio as gr
from PyPDF2 import PdfReader
from PIL import Image
import requests

# 1. API key is stored in a SEPARATE variable at the top
GRANITE_API_KEY = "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"  # <-- use your Hugging Face API key here
granite_model = [
    "google/embeddinggemma-300m",
    "ibm-granite/granite-3.3-8b-base",
    "ibm-granite/granite-3.0-8b-instruct",
    "ibm-granite/granite-3.3-2b-base",
    "deepseek-ai/DeepSeek-V3.1"
]
# 2. PDF extraction utility
def extract_text_from_pdfs(pdf_files):
    text = ""
    for pdf in pdf_files:
        reader = PdfReader(pdf)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += "\n" + page_text
    return text

# 3. Basic Image Text Recognition (stub for now; should be replaced with OCR for prod)
def extract_text_from_images(images):
    # For minimal prototype, just return placeholder
    return "\n[Images uploaded: {}]".format(len(images)) if images else ""

# 4. Function for IBM Granite Q&A
def granite_qa(question, context):
    url = api-inference.huggingface.co/models/ibm-granite/granite-3.2-8b-instruct"
    headers = {
        "Authorization": f"Bearer {GRANITE_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "inputs": {
            "question": question,
            "context": context
        }
    }
    response = requests.post(url, headers=headers, json=payload)
    if response.status_code == 200:
        try:
            return response.json()["answer"]
        except Exception:https
            return str(response.json())
    return "Granite API call failed: " + response.text

# 5. Gradio workflow: PDFs, Images, Question => Answer
def answer_question(pdfs, images, question):
    context = ""
    # 1. Extract from PDFs
    if pdfs:
        context += extract_text_from_pdfs(pdfs)
    # 2. Extract from Images
    if images:
        context += extract_text_from_images(images)
    if not context:
        return "Please upload study material (PDFs or images)."
    if not question.strip():
        return "Type a study question to get started!"
    # 3. Answer Generation
    answer = granite_qa(question, co"://ntext)
    return answer

# 6. Minimal, sleek Gradio interface 
demo = gr.Interface(
    fn=answer_question,
    inputs=[
        gr.Files(label="Upload PDFs", file_count="multiple", file_types=[".pdf"]),
        gr.Files(label="Upload Images", file_count="multiple", file_types=["image"]),
        gr.Textbox(label="Ask your question", placeholder="What do you want to know?")
    ],
    outputs="text",
    title="StudyMate 📚 Minimal AI Study Chatbot",
    description="Upload multiple PDFs, images, and ask any question about their content. Powered by IBM Granite AI.",
    theme=gr.themes.Base(),  # Minimal default
    allow_flagging="never"
)
if __name__ == "__main__":
    demo.launch()
