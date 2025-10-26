import asyncio
import logging
from app.routers.auth import register_user
from app.models.user import UserRegister
from app.database import db_client

# Enable logging
logging.basicConfig(level=logging.DEBUG)

async def debug_register():
    print("=== DEBUGGING USER REGISTRATION ===")

    # Test 1: Check if email exists first
    print("\n--- Test 1: Check existing emails ---")
    try:
        existing_users = await db_client.search('users', {})
        print(f"[INFO] Found {len(existing_users)} existing users")
        emails = [user['email'] for user in existing_users]
        print(f"[INFO] Existing emails: {emails}")
    except Exception as e:
        print(f"[ERROR] Failed to check existing users: {e}")

    # Test 2: Direct database test with unique email
    print("\n--- Test 2: Direct database creation ---")
    import time
    unique_email = f'debug_test_{int(time.time())}@example.com'

    try:
        test_user = {
            'email': unique_email,
            'password_hash': 'simple_password',
            'api_key': f'api_key_{int(time.time())}',
            'plan_level': 'free',
            'is_supporter': 0,
            'name': 'Debug Test'
        }
        print(f"[INFO] Attempting to create user: {test_user}")
        result = await db_client.create('users', test_user)
        print(f"[SUCCESS] Direct DB create success: {result}")
    except Exception as e:
        print(f"[ERROR] Direct DB create failed: {e}")

    # Test 3: Function call test with valid password
    print("\n--- Test 3: Function call test ---")
    try:
        unique_email_2 = f'debug_function_{int(time.time()) + 1}@example.com'
        user_data = UserRegister(
            email=unique_email_2,
            password='testpassword123',  # 15 characters, valid
            name='Debug Function'
        )
        print(f"[INFO] Attempting to register user: {user_data.email}")
        result = await register_user(user_data)
        print(f"[SUCCESS] Function call success: {result}")
    except Exception as e:
        print(f"[ERROR] Function call failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(debug_register())