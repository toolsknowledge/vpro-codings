from io import BytesIO

from pypdf import PdfReader


def extract_pages(pdf_bytes):
    """Return a list of (page_number, text) for pages that contain text."""
    reader = PdfReader(BytesIO(pdf_bytes))
    pages = []
    for number, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        if text:
            pages.append((number, text))
    return pages
