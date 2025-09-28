from fastapi import FastAPI
from app.routes import messages
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Chat API", version="0.1.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ou seu frontend específico
    allow_methods=["*"],
    allow_headers=["*"]
)

# Incluir router
app.include_router(messages.router, prefix="/messages", tags=["messages"])
