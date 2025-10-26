from fastapi import APIRouter, Depends, HTTPException
from app.models.thread import ThreadCreate, ThreadStatus
from app.dependencies import get_current_user
from app.database import db_client

router = APIRouter(prefix="/api/v1/threads", tags=["Threads"])

@router.post("/", status_code=201)
async def create_or_get_thread(thread_data: ThreadCreate, current_user: dict = Depends(get_current_user)):
    import logging
    logger = logging.getLogger(__name__)

    logger.info(f"Thread creation attempt: thread_id={thread_data.thread_id}, user_id={current_user['id']}")

    existing = await db_client.search("threads", {"external_page_id": thread_data.thread_id})

    if existing:
        logger.info(f"Thread already exists: {thread_data.thread_id}")
        return {"status": "exists", "thread": existing[0]}

    user_threads = await db_client.search("threads", {"usuario_proprietario_id": current_user["id"]})

    max_sites = getattr(current_user, "max_sites", 3)  # Default to 3 if not provided
    if len(user_threads) >= max_sites:
        logger.warning(f"User {current_user['id']} reached thread limit: {len(user_threads)} >= {max_sites}")
        raise HTTPException(403, f"Limit reached: {max_sites} sites maximum")

    thread_payload = {
        "external_page_id": str(thread_data.thread_id),
        "usuario_proprietario_id": int(current_user["id"]),
        "title": str(thread_data.page_title) if thread_data.page_title else "Untitled",
        "url": str(thread_data.page_url) if thread_data.page_url else "https://example.com"
    }

    logger.info(f"Creating thread with payload: {thread_payload}")

    try:
        logger.debug(f"Attempting to create thread with payload: {thread_payload}")
        created_thread = await db_client.create("threads", thread_payload)
        logger.info(f"Thread created successfully: {created_thread}")
        # Construct the response with the known data
        thread_response = {
            "id": created_thread["id"],
            "external_page_id": thread_data.thread_id,
            "usuario_proprietario_id": current_user["id"],
            "title": thread_data.page_title,
            "url": thread_data.page_url
        }
        return {"status": "created", "thread": thread_response}
        # Construct the response with the known data
        thread_response = {
            "id": created_thread["id"],
            "external_page_id": thread_data.thread_id,
            "usuario_proprietario_id": current_user["id"],
            "title": thread_data.page_title,
            "url": thread_data.page_url
        }
        return {"status": "created", "thread": thread_response}
    except Exception as e:
        logger.error(f"Failed to create thread: {e}")
        logger.error(f"Thread payload: {thread_payload}")
        # Try to get more details from the database client error
        import traceback
        logger.error(f"Full traceback: {traceback.format_exc()}")
        logger.exception("Detailed error information:")
        raise HTTPException(500, f"Thread creation failed: {str(e)}")

@router.get("/{thread_id}/status")
async def get_thread_status(thread_id: str):
    try:
        threads = await db_client.search("threads", {"external_page_id": thread_id})

        if not threads:
            return {
                "exists": False,
                "is_active": False,
                "moderation_enabled": False,
                "owner_plan": None,
                "comment_count": 0
            }

        thread = threads[0]

        users = await db_client.search("users", {"id": thread["usuario_proprietario_id"]})
        owner = users[0] if users else {}

        comments = await db_client.search("comments", {
            "thread_referencia_id": thread["id"],
            "is_approved": 1
        })

        return {
            "exists": True,
            "is_active": bool(thread.get("is_active", 1)),
            "moderation_enabled": bool(thread.get("moderation_enabled", 1)),
            "owner_plan": owner.get("plan_level", "unknown"),
            "comment_count": len(comments)
        }
    except Exception as e:
        # Log the error and return a safe default response
        import logging
        logging.error(f"Error getting thread status for {thread_id}: {e}")
        return {
            "exists": False,
            "is_active": False,
            "moderation_enabled": False,
            "owner_plan": None,
            "comment_count": 0
        }

@router.delete("/{thread_id}", status_code=204)
async def delete_thread(thread_id: str, current_user: dict = Depends(get_current_user)):
    threads = await db_client.search("threads", {"external_page_id": thread_id})
    
    if not threads:
        raise HTTPException(404, "Thread not found")
    
    thread = threads[0]
    
    if thread["usuario_proprietario_id"] != current_user["id"]:
        raise HTTPException(403, "You can only delete your own threads")
    
    comments = await db_client.search("comments", {"thread_referencia_id": thread["id"]})
    
    for comment in comments:
        await db_client.delete("comments", comment["id"])
    
    await db_client.delete("threads", thread["id"])
    
    return {"message": f"Thread '{thread_id}' and {len(comments)} comments deleted"}