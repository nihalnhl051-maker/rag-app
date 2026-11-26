from fastapi import FastAPI, UploadFile, File, HTTPException

from app.services.pdf_reader import extract_pages
from app.services.chunking import chunk_pages

app = FastAPI(title="RAG App")

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")

    data = await file.read()
    if len(data) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="File too large (max 10 MB)")

    pages = extract_pages(data)
    if not pages:
        raise HTTPException(status_code=422, detail="No text found. Is this a scanned PDF?")

    chunks = chunk_pages(pages)
    return {
        "filename": file.filename,
        "pages_with_text": len(pages),
        "total_chunks": len(chunks),
        "first_chunk": chunks[0],
    }