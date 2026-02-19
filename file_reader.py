import os
from PyPDF2 import PdfReader
from docx import Document


def read_pdf(file_path):
    """
    Extracts text from a PDF file.
    """
    text = ""
    reader = PdfReader(file_path)

    for page in reader.pages:
        text += page.extract_text() + "\n"

    return text.strip()


def read_docx(file_path):
    """
    Extracts text from a DOCX file.
    """
    text = ""
    document = Document(file_path)

    for para in document.paragraphs:
        text += para.text + "\n"

    return text.strip()


def read_file(file_path):
    """
    Detects file type and extracts text accordingly.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError("File not found")

    if file_path.endswith(".pdf"):
        return read_pdf(file_path)
    elif file_path.endswith(".docx"):
        return read_docx(file_path)
    elif file_path.endswith(".txt"):
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read().strip()
    else:
        raise ValueError("Unsupported file format. Use PDF, DOCX, or TXT.")
if __name__ == "__main__":
    path = input("Enter file path (PDF or DOCX): ")
    content = read_file(path)
    print("\nEXTRACTED TEXT:\n")
    print(content[:1000])  # print first 1000 chars

