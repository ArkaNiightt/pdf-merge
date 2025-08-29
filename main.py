from app.service.script import merge_pdfs
from app.config.config import get_pdf_path, get_result_path


merge_pdfs(
    name_file="PDF_UNICO_ENTRADAS",
    pdf_path=get_pdf_path(),
    result_path=get_result_path()
)
