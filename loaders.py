import pdfplumber
from docx import Document
import os 

def read_pdf(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text

def read_docx(file_path):
    doc = Document(file_path)
    text = "\n".join([para.text for para in doc.paragraphs])
    return 

def read_text(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()
    
def load_file(file_path):
    ext = os.path.splitext(file_path)[1].lower()
    if ext == '.pdf':
        return read_pdf(file_path)
    elif ext == '.docx':
        return read_docx(file_path)
    elif ext == '.txt':
        return read_text(file_path)
    else:   
        raise ValueError("Unsupported file format")