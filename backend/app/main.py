from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .tools  import get_reply_to_customer

app = FastAPI(title="Nom Nom API")

# --- CORS Setup so Streamlit frontend can talk to backend ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://localhost:8501"] for safety
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Request/Response Models ---
class ChatRequest(BaseModel):
    conversation_history: str
    user_input: str

class ChatResponse(BaseModel):
    reply: str
    updated_history: str

# --- Routes ---
@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Endpoint for conversation between customer and assistant.
    """
    try:
        reply, updated_history = get_reply_to_customer(
            request.conversation_history, request.user_input
        )
        return ChatResponse(reply=reply, updated_history=updated_history)
    except Exception as e:
        return ChatResponse(
            reply="An unexpected backend error occurred. Please try again later.",
            updated_history=request.conversation_history,
        )

@app.get("/")
async def root():
    return {"message": "Nom Nom backend is running 🚀"}
