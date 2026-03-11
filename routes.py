from fastapi import APIRouter, UploadFile, File, HTTPException
from app.schemas import QuestionRequest
from app.document_loader import load_document_from_bytes
from app.embedding_service import create_embeddings
from app.vector_store import store_embeddings
from app.rag_service import chunk_text, generate_answer

router = APIRouter()


@router.post("/upload-document")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename.lower().endswith((".pdf", ".txt")):
        raise HTTPException(status_code=400, detail="Unsupported file format")


    contents = await file.read()

    text = load_document_from_bytes(contents, file.filename)

    chunks = chunk_text(text)

    embeddings = create_embeddings(chunks)

    store_embeddings(embeddings, chunks)

    return {
        "message": "Document uploaded and processed successfully",
        "total_chunks": len(chunks)
    }


@router.post("/ask-document")
def ask_document(request: QuestionRequest):

    if not request.question:
        raise HTTPException(status_code=400, detail="Question cannot be empty")

    answer = generate_answer(request.question)

    return {"answer": answer}