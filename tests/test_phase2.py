from src.ingestion.pdf_parser import extract_text_from_pdf
from src.ingestion.text_cleaner import clean_parsed_pdf
from src.ingestion.chunker import chunk_document

result = extract_text_from_pdf("../data/raw/Rajalakshmi Satapathy CV.pdf")
cleaned = clean_parsed_pdf(result)
chunks = chunk_document(cleaned)

print(f"Total chunks: {len(chunks)}")
print()

for chunk in chunks:
    print(f"[{chunk['section']}] {chunk['chunk_id']}")
    print(f"{chunk['text'][:150]}")
    print()