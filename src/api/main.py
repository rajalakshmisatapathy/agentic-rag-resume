from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from pathlib import Path
import shutil

from src.retrieval.retriever import retrieve_and_answer
from src.ingestion.pdf_parser import extract_text_from_pdf
from src.ingestion.text_cleaner import clean_parsed_pdf
from src.ingestion.chunker import chunk_document
from src.embeddings.embedder import embed_chunks
from src.vectorstore.chroma_store import store_chunks
from src.agents.graph import run_agent
from src.config import RAW_DIR

from fastapi.middleware.cors import CORSMiddleware



app = FastAPI(
    title="Agentic RAG Resume Q&A",
    description="Upload a resume and ask questions about the candidate.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class QuestionRequest(BaseModel):
    question: str


class QuestionResponse(BaseModel):
    question: str
    answer:   str


@app.post("/upload")
async def upload_resume(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")

    save_path = RAW_DIR / file.filename
    with open(save_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    # Run ingestion pipeline
    parsed   = extract_text_from_pdf(save_path)
    cleaned  = clean_parsed_pdf(parsed)
    chunks   = chunk_document(cleaned)
    chunks   = embed_chunks(chunks)
    store_chunks(chunks)

    return {"message": f"Resume '{file.filename}' uploaded and indexed successfully."}


@app.post("/ask", response_model=QuestionResponse)
async def ask_question(request: QuestionRequest):
    if not request.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    result = retrieve_and_answer(request.question)

    return QuestionResponse(
        question=request.question,
        answer=result["answer"]
    )


@app.get("/health")
async def health():
    return {"status": "ok"}