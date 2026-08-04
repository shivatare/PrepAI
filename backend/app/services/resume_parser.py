import fitz
import docx


def parse_pdf(filepath: str):

    text = ""

    document = fitz.open(filepath)

    for page in document:
        text += page.get_text()

    document.close()

    return text


def parse_docx(filepath: str):

    text = ""

    document = docx.Document(filepath)

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    return text


def parse_resume(filepath: str):

    if filepath.lower().endswith(".pdf"):
        return parse_pdf(filepath)

    elif filepath.lower().endswith(".docx"):
        return parse_docx(filepath)

    return ""