import os
from PyPDF2 import PdfMerger


def merge_pdfs(name_file: str, pdf_path: str, result_path: str):
    pasta_pdfs = pdf_path

    merger = PdfMerger()

    files = [f for f in os.listdir(pasta_pdfs) if f.endswith(".pdf")]
    amount_pdfs = len(files)

    files.sort()

    for pdf in files:
        pdf_path = os.path.join(pasta_pdfs, pdf)
        merger.append(pdf_path)

    result_file = os.path.join(result_path, f"{name_file}_{amount_pdfs}.pdf")
    merger.write(result_file)
    merger.close()

    print(f"Caminho do arquivo final: {result_file}")
