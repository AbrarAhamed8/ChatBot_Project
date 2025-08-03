from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from memory import get_user_profile, update_user_profile
from llm_api import generate_response

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/chat")
async def chat_endpoint(request: Request):
    data = await request.json()
    user_id = data.get("user_id")
    prompt = data.get("prompt")
    
    # Get user's conversation history
    profile = get_user_profile(user_id)
    memory = profile.get("history", [])
    
    # Generate response
    response = generate_response(prompt, memory)
    
    # Update conversation history
    memory.append({"role": "user", "content": prompt})
    if isinstance(response, str):
        memory.append({"role": "assistant", "content": response})
        update_user_profile(user_id, {"history": memory})
        return {"reply": response}
    else:
        # Handle error responses
        return {"reply": response.get("message", "An error occurred")}