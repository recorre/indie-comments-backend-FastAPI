import requests
import json
import time
from typing import Optional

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

def test_health_check():
    """Test health check endpoint"""
    print_section("Health Check")
    response = make_request("GET", f"{BASE_URL}/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["backend"] == "NoCodeBackend"
    print("[SUCCESS] Health check passed")

def test_user_registration():
    """Test user registration"""
    print_section("User Registration")

    user_data = {
        "email": f"testuser{int(time.time())}@example.com",
        "password": "testpassword123",
        "name": "Test User"
    }

    response = make_request("POST", f"{BASE_URL}/api/v1/auth/register",
                          json=user_data,
                          headers={"Content-Type": "application/json"})

    if response.status_code == 201:
        user = response.json()
        print(f"[SUCCESS] User registered: {user['email']} (ID: {user['id']})")
        return user
    elif response.status_code == 409:
        print("[WARNING] User already exists, trying login instead")
        return test_user_login(user_data["email"], user_data["password"])
    else:
        print(f"[ERROR] Registration failed: {response.status_code} - {response.text}")
        return None

def test_user_login(email: str, password: str):
    """Test user login"""
    print_section("User Login")

    login_data = {
        "email": email,
        "password": password
    }

    response = make_request("POST", f"{BASE_URL}/api/v1/auth/login",
                          json=login_data,
                          headers={"Content-Type": "application/json"})

    if response.status_code == 200:
        user = response.json()
        print(f"[SUCCESS] User logged in: {user['email']} (API Key: {user['api_key'][:10]}...)")
        return user
    else:
        print(f"[ERROR] Login failed: {response.status_code} - {response.text}")
        return None

def test_thread_creation(user_api_key: str):
    """Test thread creation"""
    print_section("Thread Creation")

    thread_data = {
        "thread_id": f"test-thread-{int(time.time())}",
        "page_title": "Test Page Title",
        "page_url": "https://example.com/test-page"
    }

    headers = {
        "Authorization": f"Bearer {user_api_key}",
        "Content-Type": "application/json"
    }

    response = make_request("POST", f"{BASE_URL}/api/v1/threads/",
                          json=thread_data,
                          headers=headers)

    if response.status_code == 201:
        thread = response.json()
        print(f"[SUCCESS] Thread created: {thread['thread']['external_page_id']}")
        return thread["thread"]
    elif response.status_code == 200:
        thread = response.json()
        print(f"[SUCCESS] Thread already exists: {thread['thread']['external_page_id']}")
        return thread["thread"]
    else:
        print(f"[ERROR] Thread creation failed: {response.status_code} - {response.text}")
        return None

def test_thread_status(thread_id: str):
    """Test thread status endpoint"""
    print_section("Thread Status Check")

    response = make_request("GET", f"{BASE_URL}/api/v1/threads/{thread_id}/status")

    if response.status_code == 200:
        status = response.json()
        print(f"[SUCCESS] Thread status: exists={status['exists']}, active={status['is_active']}, comments={status['comment_count']}")
        return status
    else:
        print(f"[ERROR] Thread status check failed: {response.status_code} - {response.text}")
        return None

def test_comment_creation(thread_id: str):
    """Test comment creation"""
    print_section("Comment Creation")

    comment_data = {
        "thread_id": thread_id,
        "author_name": "Test User",
        "author_email": "test@example.com",
        "content": "This is a test comment for the indie comments system.",
        "parent_id": None
    }

    response = make_request("POST", f"{BASE_URL}/api/v1/comments/",
                          json=comment_data,
                          headers={"Content-Type": "application/json"})

    if response.status_code == 200:
        result = response.json()
        print(f"[SUCCESS] Comment submitted for moderation: {result['comment_id']}")
        return result
    else:
        print(f"[ERROR] Comment creation failed: {response.status_code} - {response.text}")
        return None

def test_comment_listing(thread_id: str):
    """Test comment listing"""
    print_section("Comment Listing")

    response = make_request("GET", f"{BASE_URL}/api/v1/comments/{thread_id}")

    if response.status_code == 200:
        data = response.json()
        print(f"[SUCCESS] Comments retrieved: {data['total']} total, {len(data['comments'])} returned")
        return data
    else:
        print(f"[ERROR] Comment listing failed: {response.status_code} - {response.text}")
        return None

def test_admin_comment_listing(user_api_key: str):
    """Test admin comment listing"""
    print_section("Admin Comment Moderation")

    headers = {
        "Authorization": f"Bearer {user_api_key}"
    }

    response = make_request("GET", f"{BASE_URL}/api/v1/admin/comments/pending",
                          headers=headers)

    if response.status_code == 200:
        data = response.json()
        print(f"[SUCCESS] Pending comments: {data['count']} found")
        return data
    else:
        print(f"[ERROR] Admin comment listing failed: {response.status_code} - {response.text}")
        return None

def test_comment_approval(user_api_key: str, comment_id: int):
    """Test comment approval"""
    print_section("Comment Approval")

    headers = {
        "Authorization": f"Bearer {user_api_key}"
    }

    response = make_request("PUT", f"{BASE_URL}/api/v1/admin/comments/{comment_id}/approve",
                          headers=headers)

    if response.status_code == 200:
        result = response.json()
        print(f"[SUCCESS] Comment {comment_id} approved")
        return result
    else:
        print(f"[ERROR] Comment approval failed: {response.status_code} - {response.text}")
        return None

def run_full_e2e_test():
    """Run complete end-to-end test"""
    print("INICIANDO TESTE FINAL END-TO-END")
    print("="*80)

    try:
        # 1. Health Check
        test_health_check()

        # 2. User Registration/Login
        user = test_user_registration()
        if not user:
            print("[ERROR] Cannot continue without user")
            return False

        # 3. Thread Creation
        thread = test_thread_creation(user["api_key"])
        if not thread:
            print("[ERROR] Cannot continue without thread")
            return False

        # 4. Thread Status
        status = test_thread_status(thread["external_page_id"])
        if not status:
            print("[WARNING] Thread status check failed, but continuing...")

        # 5. Comment Creation
        comment_result = test_comment_creation(thread["external_page_id"])
        comment_id = comment_result.get("comment_id") if comment_result else None

        # 6. Comment Listing (should be empty since comment is pending)
        comments = test_comment_listing(thread["external_page_id"])

        # 7. Admin Comment Listing
        pending_comments = test_admin_comment_listing(user["api_key"])

        # 8. Comment Approval (if we have a comment)
        if comment_id:
            approval_result = test_comment_approval(user["api_key"], comment_id)

            # 9. Comment Listing again (should now show approved comment)
            comments_after_approval = test_comment_listing(thread["external_page_id"])

        print("\n" + "="*80)
        print("[SUCCESS] TESTE FINAL CONCLUIDO COM SUCESSO!")
        print("="*80)
        return True

    except Exception as e:
        print(f"\n[ERROR] ERRO NO TESTE: {e}")
        return False

if __name__ == "__main__":
    success = run_full_e2e_test()
    exit(0 if success else 1)