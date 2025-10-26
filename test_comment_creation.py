import requests
import json
import time
from typing import Optional, Dict, Any

# Configuração
BASE_URL = "http://localhost:8000"

def print_section(title: str):
    print(f"\n{'='*60}")
    print(f"[TEST] {title.upper()}")
    print(f"{'='*60}")

def make_request(method: str, url: str, **kwargs) -> requests.Response:
    """Make HTTP request with error handling"""
    try:
        response = requests.request(method, url, **kwargs)
        print(f"[{method.upper()}] {url} -> {response.status_code}")
        return response
    except Exception as e:
        print(f"[ERROR] {method.upper()} {url} -> {e}")
        raise

def test_user_registration():
    """Register a test user"""
    print_section("User Registration")
    
    user_data = {
        "name": "Test User",
        "email": f"test_{int(time.time())}@example.com",
        "password": "password123"
    }
    
    response = make_request("POST", f"{BASE_URL}/api/v1/auth/register",
                           json=user_data,
                           headers={"Content-Type": "application/json"})
    
    if response.status_code == 200:
        result = response.json()
        print(f"[SUCCESS] User registered: {result['user']['name']}")
        print(f"[INFO] API Key: {result['user']['api_key']}")
        return result["user"]
    else:
        print(f"[ERROR] User registration failed: {response.status_code} - {response.text}")
        return None

def test_thread_creation(api_key: str):
    """Create a test thread"""
    print_section("Thread Creation")
    
    thread_data = {
        "external_page_id": f"test-page-{int(time.time())}",
        "url": "https://example.com/test-page",
        "title": "Test Page"
    }
    
    response = make_request("POST", f"{BASE_URL}/api/v1/threads/",
                           json=thread_data,
                           headers={
                               "Content-Type": "application/json",
                               "Authorization": f"Bearer {api_key}"
                           })
    
    if response.status_code == 200:
        result = response.json()
        print(f"[SUCCESS] Thread created: {result['thread']['external_page_id']}")
        return result
    else:
        print(f"[ERROR] Thread creation failed: {response.status_code} - {response.text}")
        return None

def test_comment_creation(thread_id: str):
    """Test comment creation with correct fields"""
    print_section("Comment Creation")

    # Estrutura correta conforme CommentCreate model
    comment_data = {
        "thread_id": thread_id,
        "author_name": "Test User",
        "author_email": "test@example.com",
        "content": "This is a test comment for the indie comments system.",
        "parent_id": None
    }

    print(f"[INFO] Sending comment data: {json.dumps(comment_data, indent=2)}")

    response = make_request("POST", f"{BASE_URL}/api/v1/comments/",
                          json=comment_data,
                          headers={"Content-Type": "application/json"})

    if response.status_code == 200:
        result = response.json()
        print(f"[SUCCESS] Comment submitted for moderation: {result['comment_id']}")
        return result
    else:
        print(f"[ERROR] Comment creation failed: {response.status_code} - {response.text}")
        print(f"[ERROR] Response body: {response.text}")
        return None

def test_comment_flow():
    """Test the complete comment creation flow"""
    print("\nINICIANDO TESTE DE CRIAÇÃO DE COMENTÁRIOS")
    print("="*80)

    try:
        # 1. Register/Login user
        user = test_user_registration()
        if not user:
            print("[ERROR] Cannot continue without user")
            return False

        # 2. Create thread
        thread = test_thread_creation(user["api_key"])
        if not thread:
            print("[ERROR] Cannot continue without thread")
            return False

        thread_id = thread["thread_id"]
        print(f"\n[INFO] Using thread: {thread_id}")

        # 3. Create comment
        comment_result = test_comment_creation(thread_id)
        if not comment_result:
            print("[ERROR] Comment creation failed")
            return False

        print("\n[SUCCESS] Comment creation flow completed successfully!")
        print(f"Comment ID: {comment_result['comment_id']}")
        return True

    except Exception as e:
        print(f"[ERROR] Test failed with exception: {e}")
        return False

if __name__ == "__main__":
    test_comment_flow()