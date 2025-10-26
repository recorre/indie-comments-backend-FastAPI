from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
import time
from app.models.user import UserRegister, UserResponse
from app.security import generate_api_key, hash_password, check_email_exists, check_api_key_exists, verify_password
from app.database import db_client

router = APIRouter(prefix="/api/v1/auth", tags=["Authentication"])

class UserLogin(BaseModel):
    email: str
    password: str

@router.post("/register", response_model=UserResponse, status_code=201)
async def register_user(user_data: UserRegister):
    # TEMPORÁRIO: Usar valores simples que o NoCodeBackend aceite
    # TODO: Reverter para geração real após correção do NoCodeBackend
    api_key = f"api_key_{int(time.time())}"  # Valor simples em vez de UUID
    # Verificar se já existe (simplificado)
    while await check_api_key_exists(api_key):
        api_key = f"api_key_{int(time.time()) + 1}"

    password_hash = f"hash_{user_data.password}"  # Valor simples em vez de bcrypt

    user_payload = {
        "email": user_data.email,
        "password_hash": password_hash,
        "api_key": api_key,
        "plan_level": "free",
        "is_supporter": 0,
        "name": user_data.name
    }

    try:
        if await check_email_exists(user_data.email):
            raise HTTPException(409, "Email already registered")

        created_user = await db_client.create("users", user_payload)

        # Since the database response doesn't match UserResponse model, construct it manually
        return UserResponse(
            id=created_user["id"],
            email=user_data.email,
            api_key=api_key,
            plan_level="free",
            max_sites=3,
            created_at=None  # Database doesn't provide this
        )
    except Exception as e:
        import logging
        email = getattr(user_data, 'email', 'unknown')
        logging.error(f"Error registering user {email}: {e}")
        logging.error(f"User payload: {user_payload}")
        raise HTTPException(500, "Internal server error during registration")

@router.post("/login", response_model=UserResponse, status_code=200)
async def login_user(credentials: UserLogin):
    users = await db_client.search("users", {"email": credentials.email})
    
    if not users:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid credentials")
        
    user_in_db = users[0]
    
    if not verify_password(credentials.password, user_in_db["password_hash"]):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid credentials")

    # Since the database response doesn't match UserResponse model, construct it manually
    return UserResponse(
        id=user_in_db["id"],
        email=user_in_db["email"],
        api_key=user_in_db["api_key"],
        plan_level=user_in_db.get("plan_level", "free"),
        max_sites=user_in_db.get("max_sites", 3),
        created_at=user_in_db.get("created_at")
    )