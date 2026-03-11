from fastapi import FastAPI
from dotenv import load_dotenv
import os

load_dotenv()

from app.routes import router

app = FastAPI(title="Document RAG API")

app.include_router(router)

@app.get("/")
def home():
    return {"message": "RAG API Running"}