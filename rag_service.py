import os
import numpy as np
from google import genai
from fastapi import HTTPException

from app.embedding_service import create_embeddings
from app.vector_store import search


def chunk_text(text, chunk_size=400):

    chunks = []

    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i+chunk_size])

    return chunks


def generate_answer(question):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=500, detail="GEMINI_API_KEY is missing in .env file")

    client = genai.Client(api_key=api_key)

    question_embedding = create_embeddings([question])

    chunks = search(np.array(question_embedding))

    context = "\n".join(chunks)

    prompt = f"""
    Context:
    {context}

    Question:
    {question}

    Answer using only the context above.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text