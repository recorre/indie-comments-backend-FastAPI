import httpx
import logging
from typing import List, Dict, Any, Optional
from fastapi import HTTPException
from app.config import settings

logger = logging.getLogger(__name__)

class NoCodeBackendClient:
    def __init__(self, base_url: str, api_key: str, instance_name: str):
        self.base_url = base_url
        self.api_key = api_key
        self.instance_name = instance_name
        self.client = httpx.AsyncClient(
            timeout=httpx.Timeout(30.0),
            headers={"Authorization": f"Bearer {api_key}"}
        )

    async def search(self, table: str, filters: Dict[str, Any]) -> List[Dict[str, Any]]:
        url = f"{self.base_url}/search/{table}?Instance={self.instance_name}"
        logger.info(f"NoCodeBackend search: {url}")
        try:
            response = await self.client.post(url, json=filters)
            response.raise_for_status()
            data = response.json()
            result = data.get("data", data) if isinstance(data, dict) else data
            logger.info(f"NoCodeBackend search result: {len(result)} records")
            return result
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 500:
                logger.error(f"NoCodeBackend 500 error in search: {e.response.text}")
                # Return empty list instead of crashing
                return []
            raise
        except Exception as e:
            logger.error(f"NoCodeBackend search error: {e}")
            raise
    async def search(self, table: str, filters: Dict[str, Any]) -> List[Dict[str, Any]]:
        url = f"{self.base_url}/search/{table}?Instance={self.instance_name}"
        logger.info(f"NoCodeBackend search: {url}")
        try:
            response = await self.client.post(url, json=filters)
            response.raise_for_status()
            data = response.json()
            result = data.get("data", data) if isinstance(data, dict) else data
            logger.info(f"NoCodeBackend search result: {len(result)} records")
            return result
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 500:
                logger.error(f"NoCodeBackend 500 error in search: {e.response.text}")
                # Return empty list instead of crashing
                return []
            raise
        except Exception as e:
            logger.error(f"NoCodeBackend search error: {e}")
            raise

    async def create(self, collection: str, data: dict):
        url = f"{self.base_url}/create/{collection}?Instance={self.instance_name}"
        response = await self.client.post(url, json=data)
        response_data = response.json()
        if response.status_code >= 400:
            raise Exception(f"Error creating {collection}: {response_data}")
        return response_data

    async def update(self, table: str, id: int, data: Dict[str, Any]) -> Dict[str, Any]:
        url = f"{self.base_url}/update/{table}/{id}?Instance={self.instance_name}"
        logger.info(f"NoCodeBackend update: {url} with data {data}")
        try:
            response = await self.client.put(url, json=data)
            response.raise_for_status()
            result = response.json()
            logger.info(f"NoCodeBackend update result: {result}")
            return result
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 500:
                logger.error(f"NoCodeBackend 500 error in update: {e.response.text}")
                raise HTTPException(500, "Database update failed due to server error")
            raise
        except Exception as e:
            logger.error(f"NoCodeBackend update error: {e}")
            raise

    async def delete(self, table: str, id: int) -> bool:
        url = f"{self.base_url}/delete/{table}/{id}?Instance={self.instance_name}"
        logger.info(f"NoCodeBackend delete: {url}")
        try:
            response = await self.client.delete(url)
            success = response.status_code == 200
            logger.info(f"NoCodeBackend delete result: {success}")
            return success
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 500:
                logger.error(f"NoCodeBackend 500 error in delete: {e.response.text}")
                return False  # Return false instead of crashing
            raise
        except Exception as e:
            logger.error(f"NoCodeBackend delete error: {e}")
            raise

db_client = NoCodeBackendClient(
    base_url=settings.nocodebackend_base_url,
    api_key=settings.nocodebackend_api_key,
    instance_name=settings.nocodebackend_instance
)