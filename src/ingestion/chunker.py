import re
from typing import Dict, List
from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.config import CHUNK_SIZE, CHUNK_OVERLAP

RESUME_SECTION_HEADERS = [
    r"experience", r"work experience", r"employment",
    r"education", r"academic",
    r"skills", r"technical skills", r"core competencies",
    r"projects", r"personal projects",
    r"certifications", r"awards",
    r"summary", r"objective", r"profile",
    r"publications", r"languages",
]

SECTION_PATTERN = re.compile(
    r"^(" + "|".join(RESUME_SECTION_HEADERS) + r")\s*[:\-]?\s*$",
    flags=re.IGNORECASE | re.MULTILINE
)


def split_into_sections(text: str) -> List[Dict]:
    matches = list(SECTION_PATTERN.finditer(text))

    if not matches:
        return [{"section_name": "general", "content": text}]

    sections = []
    for i, match in enumerate(matches):
        section_name = match.group(0).strip().lower()
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        content = text[start:end].strip()

        if content:
            sections.append({
                "section_name": section_name,
                "content": content,
            })

    return sections


def chunk_document(parsed_pdf: Dict) -> List[Dict]:
    full_text = "\n\n".join(
        page["cleaned_text"]
        for page in parsed_pdf["pages"]
        if page.get("cleaned_text")
    )

    sections = split_into_sections(full_text)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ".", " ", ""],
    )

    chunks = []
    chunk_index = 0

    for section in sections:
        raw_chunks = splitter.split_text(section["content"])

        for raw_chunk in raw_chunks:
            chunks.append({
                "chunk_id":    f"{parsed_pdf['filename']}::chunk_{chunk_index}",
                "chunk_index": chunk_index,
                "text":        raw_chunk,
                "section":     section["section_name"],
                "filename":    parsed_pdf["filename"],
                "filepath":    parsed_pdf["filepath"],
                "char_count":  len(raw_chunk),
            })
            chunk_index += 1

    return chunks