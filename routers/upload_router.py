import os
from fastapi import APIRouter, UploadFile, File, HTTPException
from chroma_client import get_general_collection
from file_utils import (
    extract_text_from_pdf,
    extract_text_from_txt,
    extract_text_from_docx,
    chunk_text
)

router = APIRouter(prefix="/upload", tags=["Upload"])


@router.post("/")
async def upload_document(file: UploadFile = File(...)):

    
    if not file.filename.endswith((".pdf", ".txt", ".docx")):
        raise HTTPException(
            status_code=400,
            detail="Only PDF, DOCX, and TXT files are supported"
        )

    
    os.makedirs("data", exist_ok=True)
    temp_path = f"data/{file.filename}"

    with open(temp_path, "wb") as f:
        f.write(await file.read())

    
    if file.filename.endswith(".pdf"):
        text = extract_text_from_pdf(temp_path)

    elif file.filename.endswith(".docx"):
        text = extract_text_from_docx(temp_path)

    elif file.filename.endswith(".txt"):
        text = extract_text_from_txt(temp_path)

    else:
        raise HTTPException(status_code=400, detail="Unsupported file type")

    # ✅ Split into chunks
    chunks = chunk_text(text)

    # ✅ Get SINGLE shared collection
    collection = get_general_collection()

    # ✅ Prepare IDs + metadata
    ids = [f"{file.filename}_{i}" for i in range(len(chunks))]
    metadatas = [
        {"source": file.filename, "chunk_index": i}
        for i in range(len(chunks))
    ]

    
    collection.add(
        ids=ids,
        documents=chunks,
        metadatas=metadatas
    )

    return {
        "message": f"Stored {len(chunks)} chunks in general_collection"
    }