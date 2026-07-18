from src.ingestion.pdf_parser import extract_text_from_pdf
from src.ingestion.text_cleaner import clean_parsed_pdf
from src.ingestion.chunker import chunk_document
from src.embeddings.embedder import embed_chunks

result = extract_text_from_pdf("../data/raw/Rajalakshmi Satapathy CV.pdf")
cleaned = clean_parsed_pdf(result)
chunks = chunk_document(cleaned)

embedded_chunks = embed_chunks(chunks)

print(f"Total chunks embedded : {len(embedded_chunks)}")
print(f"Vector dimensions     : {len(embedded_chunks[0]['embedding'])}")
print(f"First chunk section   : {embedded_chunks[0]['section']}")
print(f"First vector preview  : {embedded_chunks[0]['embedding'][:5]}")
