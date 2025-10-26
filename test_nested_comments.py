import requests
import json
import time
from typing import Optional, Dict, List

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
    """Test user registration"""
    print_section("User Registration")

    user_data = {
        "email": f"nestedtest{int(time.time())}@example.com",
        "password": "testpassword123",
        "name": "Nested Test User"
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
        "thread_id": f"nested-test-thread-{int(time.time())}",
        "page_title": "Nested Comments Test Page",
        "page_url": "https://example.com/nested-test"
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

def create_comment(thread_id: str, content: str, parent_id: Optional[int] = None):
    """Create a comment"""
    comment_data = {
        "thread_id": thread_id,
        "author_name": "Nested Test User",
        "author_email": "nested@example.com",
        "content": content,
        "parent_id": parent_id
    }

    response = make_request("POST", f"{BASE_URL}/api/v1/comments/",
                          json=comment_data,
                          headers={"Content-Type": "application/json"})

    if response.status_code == 200:
        result = response.json()
        print(f"[SUCCESS] Comment submitted: {result['comment_id']} (parent: {parent_id})")
        return result["comment_id"]
    else:
        print(f"[ERROR] Comment creation failed: {response.status_code} - {response.text}")
        return None

def approve_comment(user_api_key: str, comment_id: int):
    """Approve a comment via admin endpoint"""
    headers = {
        "Authorization": f"Bearer {user_api_key}"
    }

    response = make_request("PUT", f"{BASE_URL}/api/v1/admin/comments/{comment_id}/approve",
                          headers=headers)

    if response.status_code == 200:
        print(f"[SUCCESS] Comment {comment_id} approved")
        return True
    else:
        print(f"[ERROR] Comment approval failed: {response.status_code} - {response.text}")
        return False

def get_comments(thread_id: str):
    """Get comments for a thread"""
    response = make_request("GET", f"{BASE_URL}/api/v1/comments/{thread_id}")

    if response.status_code == 200:
        data = response.json()
        print(f"[SUCCESS] Retrieved {data['total']} comments")
        return data
    else:
        print(f"[ERROR] Comment retrieval failed: {response.status_code} - {response.text}")
        return None

def print_comment_tree(comments: List[Dict], level: int = 0):
    """Print comment tree structure"""
    indent = "  " * level
    for comment in comments:
        print(f"{indent}📝 Comment ID {comment['id']}: {comment['content'][:50]}...")
        if comment.get('replies'):
            print_comment_tree(comment['replies'], level + 1)

def test_nested_comments():
    """Test nested comments functionality"""
    print("INICIANDO TESTE DE COMENTÁRIOS ANINHADOS")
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

        # 3. Create root comment
        print_section("Creating Root Comment")
        root_comment_id = create_comment(thread_id, "This is the root comment for nested testing.")
        if not root_comment_id:
            return False

        # 4. Create child comment (reply to root)
        print_section("Creating Child Comment")
        child_comment_id = create_comment(thread_id, "This is a reply to the root comment.", root_comment_id)
        if not child_comment_id:
            return False

        # 5. Create grandchild comment (reply to child)
        print_section("Creating Grandchild Comment")
        grandchild_comment_id = create_comment(thread_id, "This is a reply to the child comment.", child_comment_id)
        if not grandchild_comment_id:
            return False

        # 6. Create another root comment
        print_section("Creating Another Root Comment")
        another_root_id = create_comment(thread_id, "This is another root comment.")
        if not another_root_id:
            return False

        # 7. Approve all comments
        print_section("Approving All Comments")
        comment_ids = [root_comment_id, child_comment_id, grandchild_comment_id, another_root_id]
        for comment_id in comment_ids:
            if not approve_comment(user["api_key"], comment_id):
                print(f"[WARNING] Failed to approve comment {comment_id}")

        # 8. Retrieve and verify nested structure
        print_section("Retrieving Comments and Verifying Nesting")
        comments_data = get_comments(thread_id)
        if not comments_data:
            return False

        comments = comments_data["comments"]
        print(f"\n[INFO] Comment tree structure:")
        print_comment_tree(comments)

        # 9. Verify structure
        print_section("Verifying Comment Structure")

        # Should have 2 root comments
        root_comments = [c for c in comments if not c.get('parent_referencia_id')]
        print(f"Root comments found: {len(root_comments)} (expected: 2)")

        # Find the root comment with replies
        root_with_replies = None
        for root in root_comments:
            if root['id'] == root_comment_id:
                root_with_replies = root
                break

        if root_with_replies:
            print(f"Root comment {root_comment_id} has {len(root_with_replies.get('replies', []))} direct replies")

            # Check child comment
            child_comment = None
            for reply in root_with_replies.get('replies', []):
                if reply['id'] == child_comment_id:
                    child_comment = reply
                    break

            if child_comment:
                print(f"Child comment {child_comment_id} has {len(child_comment.get('replies', []))} replies")

                # Check grandchild comment
                grandchild_comment = None
                for reply in child_comment.get('replies', []):
                    if reply['id'] == grandchild_comment_id:
                        grandchild_comment = reply
                        break

                if grandchild_comment:
                    print(f"Grandchild comment {grandchild_comment_id} found successfully")
                    print("[SUCCESS] Nested comment structure verified!")
                else:
                    print("[ERROR] Grandchild comment not found in expected location")
                    return False
            else:
                print("[ERROR] Child comment not found in expected location")
                return False
        else:
            print("[ERROR] Root comment with replies not found")
            return False

        print("\n" + "="*80)
        print("[SUCCESS] TESTE DE COMENTÁRIOS ANINHADOS CONCLUÍDO COM SUCESSO!")
        print("="*80)
        return True

    except Exception as e:
        print(f"\n[ERROR] ERRO NO TESTE: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_nested_comments()
    exit(0 if success else 1)