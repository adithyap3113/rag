# 📘 General RAG Document QA System

A simplified **Retrieval-Augmented Generation (RAG)** project built
using:

-   FastAPI (Backend API)
-   ChromaDB (Vector Database)
-   Sentence Transformers (Embeddings)
-   Local LLM (Llama3 / Ollama)
-   Streamlit (Frontend)

This system allows users to upload documents (PDF, DOCX, TXT) and ask
questions based on their content.

------------------------------------------------------------------------

## 🚀 Project Features

✅ Upload PDF / DOCX / TXT documents\
✅ Automatic text extraction\
✅ Chunking + Embedding generation\
✅ Persistent vector storage using ChromaDB\
✅ Semantic search retrieval\
✅ LLM-powered answers using retrieved context\
✅ Simple single shared collection (`general_collection`)

------------------------------------------------------------------------

## 🏗️ Project Architecture

Upload Document ↓ Text Extraction ↓ Chunking ↓ Embeddings ↓ ChromaDB
(general_collection) ↓ Query API ↓ LLM Answer

------------------------------------------------------------------------
    
## ⚙️ Setup Instructions

### 1️⃣ Create Python 3.11 Virtual Environment

``` bash
py -3.11 -m venv venv
```

Activate:

``` bash
venv\Scripts\activate
```

------------------------------------------------------------------------

### 2️⃣ Install Dependencies

``` bash
pip install -r requirements.txt
```

------------------------------------------------------------------------

### 3️⃣ Run FastAPI Server

``` bash
uvicorn app.main:app --reload
```

API will run at:

    http://127.0.0.1:8000

Swagger Docs:

    http://127.0.0.1:8000/docs

------------------------------------------------------------------------

## 📤 Upload Document API

POST:

    /upload/

Supported files:

-   PDF
-   DOCX
-   TXT

Documents are automatically chunked and stored in **ChromaDB**.

------------------------------------------------------------------------

## 🔎 Query Documents API

GET:

    /query/?query=your_question

The system:

1.  Searches vector database
2.  Retrieves top relevant chunks
3.  Sends context to LLM
4.  Returns conversational answer

------------------------------------------------------------------------

## 💾 ChromaDB Storage

All data is stored inside:

    chroma_store/

Collection name:

    general_collection

Automatically created if not exists.

------------------------------------------------------------------------

## 🧠 Tech Stack

  Component    Technology
  ------------ -----------------------
  Backend      FastAPI
  Vector DB    ChromaDB
  Embeddings   Sentence Transformers
  LLM          Llama3 (Ollama)
  Frontend     Streamlit

------------------------------------------------------------------------

## ✅ Recommended Python Version

Python **3.11**

------------------------------------------------------------------------

## ⭐ Future Improvements

-   Source citation in answers
-   Re-ranking models
-   Similarity threshold hallucination control
-   Multi-document filtering
-   Production deployment (Docker)

------------------------------------------------------------------------

## 👨‍💻 Author

AI Engineer Learning Project --- RAG Architecture Practice
