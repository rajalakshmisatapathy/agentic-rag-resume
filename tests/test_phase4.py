from src.ingestion.pdf_parser import extract_text_from_pdf
from src.ingestion.text_cleaner import clean_parsed_pdf
from src.ingestion.chunker import chunk_document
from src.embeddings.embedder import embed_chunks, embed_query
from src.vectorstore.chroma_store import store_chunks, query_collection

# Ingest
result  = extract_text_from_pdf("../data/raw/Rajalakshmi Satapathy CV.pdf")
cleaned = clean_parsed_pdf(result)
chunks  = chunk_document(cleaned)
chunks  = embed_chunks(chunks)
store_chunks(chunks)

# Query
question       = "What programming languages does she know?"
query_vector   = embed_query(question)
results        = query_collection(query_vector, n_results=3)

print(f"Question: {question}\n")
for r in results:
    print(f"Score   : {r['score']:.2f}")
    print(f"Section : {r['metadata']['section']}")
    print(f"Text    : {r['text'][:200]}")
    print()