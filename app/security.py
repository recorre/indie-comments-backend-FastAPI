import uuid
import bcrypt
from app.database import db_client

def generate_api_key() -> str:
    return str(uuid.uuid4())

def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt(12)).decode()

def verify_password(plain: str, hashed: str) -> bool:
    return bcrypt.checkpw(plain.encode(), hashed.encode())

async def check_email_exists(email: str) -> bool:
    users = await db_client.search("users", {"email": email})
    return len(users) > 0

async def check_api_key_exists(api_key: str) -> bool:
    users = await db_client.search("users", {"api_key": api_key})
    return len(users) > 0