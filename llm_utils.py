import requests

OLLAMA_URL = "http://localhost:11434/api/generate"


def query_llm(prompt: str, model: str = "llama3", stream: bool = False) -> str:
 
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": stream,
        "system": (
            "You are a retrieval-augmented assistant. "
            "You answer questions only using the information provided in the context documents "
            "retrieved from the user's uploaded files. "
            "Sometimes use your own trained data to answer if the question of the user is general "
            "(Eg: trying to chat with the LLM)"
            "If the answer is not found in the documents, reply clearly that no relevant information "
            "was found. Do not make up facts or guess."
            "Keep responses concise — around 4 to 7 sentences, clear, and factual."
        ),
        "options": {
            "temperature": 0.1,
            "num_predict": 300,
            "repeat_penalty": 1.1,
            "seed": 42
        }
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=120) 

        if response.status_code != 200:
            raise Exception(f"Ollama returned {response.status_code}: {response.text}")
        
        data = response.json()

        return data.get("response", "").strip()
    
    except requests.exceptions.ConnectionError:
        raise Exception("Could not connect to Ollama. Make sure `ollama serve` is running.")
    except Exception as e:
        raise Exception(f"Error communicating with LLM: {e}")
