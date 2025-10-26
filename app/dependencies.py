from fastapi import Header, HTTPException, status
from app.database import db_client

async def get_current_user(authorization: str = Header(...)) -> dict:
    if not authorization.startswith("Bearer "):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid authorization header")
    
    api_key = authorization.replace("Bearer ", "")
    
    users = await db_client.search("users", {"api_key": api_key})
    
    if not users:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid API key")
    
    return users[0]