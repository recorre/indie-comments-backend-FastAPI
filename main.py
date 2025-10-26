from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import get_allowed_origins
from app.routers import auth, threads, comments, admin

app = FastAPI(
    title="Indie Comments API",
    version="1.0.0",
    description="FastAPI proxy server for Indie Comments with NoCodeBackend"
)

# Use a função para obter as origens processadas
origins = get_allowed_origins()

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(threads.router)
app.include_router(comments.router)
app.include_router(admin.router)

@app.get("/health")
async def health_check():
    return {"status": "healthy", "backend": "NoCodeBackend"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)