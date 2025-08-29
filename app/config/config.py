import os


PDF_PATH = os.getenv("PDF_PATH")
RESULT_PATH = os.getenv("RESULT_PATH")

def get_pdf_path():
    return PDF_PATH

def get_result_path():
    return RESULT_PATH