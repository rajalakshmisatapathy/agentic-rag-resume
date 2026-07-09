import re
from typing import Dict


def clean_text(text: str) -> str:
    text = text.encode("utf-8", errors="ignore").decode("utf-8")
    text = re.sub(r" {2,}", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    lines = [line for line in text.splitlines() if line.strip()]
    text = "\n".join(lines)
    text = re.sub(r"Page \d+ of \d+", "", text, flags=re.IGNORECASE)
    text = text.strip()
    return text


def clean_parsed_pdf(parsed: Dict) -> Dict:
    cleaned_pages = []

    for page in parsed["pages"]:
        cleaned = clean_text(page["raw_text"])
        cleaned_pages.append({
            **page,
            "cleaned_text": cleaned,
            "original_char_count": page["char_count"],
            "cleaned_char_count": len(cleaned),
        })

    return {
        **parsed,
        "pages": cleaned_pages,
    }