import asyncio
import httpx
import sys
import os

# Add the project directory to Python path
sys.path.insert(0, r'C:\Users\renat\OneDrive\Documentos\hackathon\indie-comments-python')

from main import app
from fastapi.testclient import TestClient

# Create a test client
client = TestClient(app)

def test_api_endpoints():
    print("Testing API endpoints...")
    
    # Test health endpoint
    response = client.get("/health")
    print(f"Health endpoint: {response.status_code}, Response: {response.json()}")
    
    # Try to get a thread status (this should work without authentication for status check)
    response = client.get("/api/v1/threads/test-thread/status")
    print(f"Thread status endpoint: {response.status_code}, Response: {response.json()}")
    
    print("API tests completed!")

if __name__ == "__main__":
    test_api_endpoints()