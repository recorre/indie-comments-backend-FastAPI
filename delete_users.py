import asyncio
import httpx
import logging
from app.config import settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class NoCodeBackendClient:
    def __init__(self, base_url: str, api_key: str, instance_name: str):
        self.base_url = base_url
        self.api_key = api_key
        self.instance_name = instance_name
        self.client = httpx.AsyncClient(
            timeout=httpx.Timeout(30.0),
            headers={"Authorization": f"Bearer {api_key}", "Instance": instance_name}
        )

    async def search(self, table: str, filters: dict = None) -> list:
        query_params = f"Instance={self.instance_name}"
        if filters:
            for key, value in filters.items():
                query_params += f"&{key}={value}"

        url = f"{self.base_url}/read/{table}?{query_params}"
        logger.info(f"Searching {table}: {url}")

        response = await self.client.get(url)
        response.raise_for_status()
        data = response.json()
        result = data.get("data", data) if isinstance(data, dict) else data
        return result

    async def delete(self, table: str, id: int) -> bool:
        url = f"{self.base_url}/delete/{table}/{id}?Instance={self.instance_name}"
        logger.info(f"Deleting {table} id {id}: {url}")

        response = await self.client.delete(url)
        return response.status_code == 200

async def main():
    # Initialize database client
    db_client = NoCodeBackendClient(
        base_url=settings.nocodebackend_base_url,
        api_key=settings.nocodebackend_api_key,
        instance_name=settings.nocodebackend_instance
    )

    print("[ANALYZING] Checking existing data in database...")

    # Get all users
    users = await db_client.search("users")
    print(f"[DATA] Users found: {len(users)}")

    for user in users:
        print(f"  - ID: {user['id']}, Email: {user['email']}, Name: {user.get('name', 'N/A')}")

    # Get all threads
    threads = await db_client.search("threads")
    print(f"[DATA] Threads found: {len(threads)}")

    for thread in threads:
        print(f"  - ID: {thread['id']}, External ID: {thread['external_page_id']}, Owner: {thread['usuario_proprietario_id']}")

    # Get all comments
    comments = await db_client.search("comments")
    print(f"[DATA] Comments found: {len(comments)}")

    print("\n[DELETING] Removing users (except admin)...")

    # Delete users except admin (assuming admin has ID 1)
    deleted_users = 0
    for user in users:
        if user['id'] != 1:  # Keep admin user
            success = await db_client.delete("users", user['id'])
            if success:
                print(f"[SUCCESS] User deleted: {user['email']} (ID: {user['id']})")
                deleted_users += 1
            else:
                print(f"[ERROR] Failed to delete user: {user['email']} (ID: {user['id']})")

    print(f"\n[SUMMARY] Total users deleted: {deleted_users}")

    print("\n[VERIFYING] Checking if threads still exist in database...")

    # Check if threads still exist
    threads_after = await db_client.search("threads")
    print(f"[DATA] Threads after deletion: {len(threads_after)}")

    if len(threads_after) == len(threads):
        print("[SUCCESS] All threads were preserved!")
        for thread in threads_after:
            print(f"  - Thread ID: {thread['id']}, External ID: {thread['external_page_id']}")
    else:
        print("[WARNING] Some threads may have been affected!")
        print(f"  Before: {len(threads)}, After: {len(threads_after)}")

    # Check comments
    comments_after = await db_client.search("comments")
    print(f"[DATA] Comments after deletion: {len(comments_after)}")

    await db_client.client.aclose()

if __name__ == "__main__":
    asyncio.run(main())