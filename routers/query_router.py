from fastapi import APIRouter, HTTPException, Query
from chroma_client import get_general_collection
from llm_utils import query_llm

router = APIRouter(prefix="/query", tags=["Query"])


@router.get("/")
def retrieve_documents(
    query: str = Query(..., description="The question or search query text")
):

    if not query.strip():
        raise HTTPException(status_code=400, detail="Query text cannot be empty")

    
    collection = get_general_collection()

    try:
        
        results = collection.query(
            query_texts=[query],
            n_results=3,
            include=["documents", "metadatas", "distances"]
        )

        
        if not results or not results.get("documents") or not results["documents"][0]:
            context_text = "No matching results found."
        else:
            retrieved_chunks = results["documents"][0]
            context_text = "\n".join(retrieved_chunks)

        
        prompt = f"""
You are a helpful AI assistant.

Use the following document context to answer the question.

DOCUMENT CONTEXT:
{context_text}

QUESTION:
{query}

Rules:
- Answer using the context when available.
- If context does not contain the answer, respond using general knowledge.
- Clearly say when information is not from the document.
- Keep response conversational and clear.
"""

        
        response_text = query_llm(
            prompt,
            model="phi3",
            stream=False
        )

        return {
            "query": query,
            "llm_answer": response_text.strip()
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving data: {str(e)}"
        )