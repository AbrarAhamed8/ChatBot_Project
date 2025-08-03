import httpx

API_URL = "https://api.cohere.ai/v1/chat"
API_KEY = "hN49tSJtMOQNhDYNEJqFXf01oMsDjqKqtOCrypXa"

def generate_response(prompt, memory=None):
    headers = {
        "accept": "application/json",
        "content-type": "application/json",
        "authorization": f"Bearer {API_KEY}"
    }
    
    # Format conversation history for Cohere
    chat_history = []
    if memory:
        for msg in memory[-5:]:  # Keep last 5 messages for context
            message_content = str(msg.get("content", ""))
            chat_history.append({
                "role": "USER" if msg["role"] == "user" else "CHATBOT",
                "message": message_content
            })
    
    # Create a more conversational payload
    payload = {
        "message": str(prompt),
        "chat_history": chat_history,
        "model": "command",  # Use command model for better conversations
        "temperature": 0.8,  # Slightly more creative responses
        "preamble": "You are a helpful and friendly AI assistant. Be concise and engaging in your responses.",
        "connectors": None,  # Use default connectors
        "stream": False
    }
    
    try:
        resp = httpx.post(API_URL, json=payload, headers=headers, timeout=30)
        print(f"Status code: {resp.status_code}")
        print(f"Raw content: {resp.text}")
        
        if resp.status_code != 200:
            error_msg = resp.json().get("message", str(resp.text))
            return {"message": f"API error: {resp.status_code} - {error_msg}"}
            
        data = resp.json()
        if "text" in data:
            return data["text"]
        else:
            return {"message": "No response generated"}
            
    except httpx.TimeoutError:
        return {"message": "Request timed out. Please try again."}
    except Exception as e:
        return {"message": f"Error: {str(e)}"}