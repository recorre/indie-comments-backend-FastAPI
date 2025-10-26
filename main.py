from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import os
import requests

app = FastAPI()

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Environment variable for API key
NOCODEBACKEND_API_KEY = os.getenv("NOCODEBACKEND_API_KEY")

@app.get("/")
async def root():
    return {"message": "Indie Comments Backend API"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.get("/api/v1/threads/{thread_id}/status")
async def get_thread_status(thread_id: str):
    # Proxy to NoCodeBackend
    headers = {"Authorization": f"Bearer {NOCODEBACKEND_API_KEY}"}
    response = requests.get(f"https://api.nocodebackend.com/threads/{thread_id}/status", headers=headers)
    return response.json()

@app.get("/api/v1/comments/{thread_id}")
async def get_comments(thread_id: str):
    # Proxy to NoCodeBackend
    headers = {"Authorization": f"Bearer {NOCODEBACKEND_API_KEY}"}
    response = requests.get(f"https://api.nocodebackend.com/comments/{thread_id}", headers=headers)
    return response.json()

@app.post("/api/v1/comments/")
async def create_comment(comment: dict):
    # Proxy to NoCodeBackend
    headers = {"Authorization": f"Bearer {NOCODEBACKEND_API_KEY}", "Content-Type": "application/json"}
    response = requests.post("https://api.nocodebackend.com/comments/", json=comment, headers=headers)
    return response.json()