from io import BytesIO
from pypdf import PdfReader


def extract_pages(file_bytes: bytes) -> list[dict]:
    """Return a list of {"page": number, "text": text} for each page with text."""
    reader = PdfReader(BytesIO(file_bytes))
    pages = []
    for number, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        if text:
            pages.append({"page": number, "text": text})
    return pages