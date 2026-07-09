import fitz
from pathlib import Path
from typing import Dict, List
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def extract_text_from_pdf(pdf_path: str | Path) -> Dict:
    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")
    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError(f"Expected a PDF file, got: {pdf_path.suffix}")

    logger.info(f"Parsing PDF: {pdf_path.name}")

    doc = fitz.open(str(pdf_path))
    pages: List[Dict] = []

    for page_num in range(len(doc)):
        page = doc[page_num]
        raw_text = page.get_text("text")
        pages.append({
            "page_number": page_num + 1,
            "raw_text": raw_text,
            "char_count": len(raw_text),
        })

    doc.close()

    result = {
        "filename":    pdf_path.name,
        "filepath":    str(pdf_path),
        "total_pages": len(pages),
        "pages":       pages,
    }

    logger.info(f"Extracted {len(pages)} pages, {sum(p['char_count'] for p in pages)} total chars")

    return result