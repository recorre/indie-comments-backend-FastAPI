from fastapi import APIRouter, Depends, HTTPException
from app.dependencies import get_current_user
from app.database import db_client

router = APIRouter(prefix="/api/v1/admin", tags=["Admin"])

@router.put("/comments/{comment_id}/approve")
async def approve_comment(comment_id: int, current_user: dict = Depends(get_current_user)):
    comments = await db_client.search("comments", {"id": comment_id})
    
    if not comments:
        raise HTTPException(404, "Comment not found")
    
    comment = comments[0]
    
    threads = await db_client.search("threads", {"id": comment["thread_referencia_id"]})
    
    if not threads:
        raise HTTPException(404, "Thread not found")
    
    thread = threads[0]
    
    if thread["usuario_proprietario_id"] != current_user["id"]:
        raise HTTPException(403, "You can only moderate your own threads")
    
    updated = await db_client.update("comments", comment_id, {"is_approved": 1})
    
    return {"message": "Comment approved", "comment": updated}

@router.get("/comments/pending")
async def list_pending_comments(current_user: dict = Depends(get_current_user)):
    try:
        # Use the correct field name for filtering
        pending_comments = await db_client.search("admin_comments_view", {
            "api_key": current_user["api_key"],
            "is_approved": 0
        })

        return {
            "pending": pending_comments,
            "count": len(pending_comments)
        }
    except Exception as e:
        import logging
        logging.error(f"Error listing pending comments for user {current_user['id']}: {e}")
        # Return empty list on error to avoid breaking the admin interface
        return {
            "pending": [],
            "count": 0
        }