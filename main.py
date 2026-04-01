import os 
from dotenv import load_dotenv
from PyPDF2 import PdfReader

def get_pdf(pdf_docs):
    pdf_text = ""
    for pdf in pdf_docs:
        pdf_reader = PdfReader(pdf)
        for page in pdf_reader.pages:
            pdf_text = page.extract_text()
    return pdf_text
        redis
def main():
    print("Hello from rag!")


if __name__ == "__main__":
    main()
