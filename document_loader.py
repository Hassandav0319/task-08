import io
import PyPDF2


def load_document_from_bytes(contents: bytes, filename: str) -> str:

    filename_lower = filename.lower()
    
    if filename_lower.endswith(".pdf"):
        text = ""
        reader = PyPDF2.PdfReader(io.BytesIO(contents))
        for page in reader.pages:
            text += page.extract_text() or ""
        return text

    elif filename_lower.endswith(".txt"):
        try:
            return contents.decode("utf-8")
        except UnicodeDecodeError:
            return contents.decode("latin-1", errors="replace")

    else:
        raise ValueError("Unsupported file format")