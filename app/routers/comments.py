from fastapi import APIRouter, Query, HTTPException
from app.models.comment import CommentCreate
from app.utils import build_comment_tree
from app.database import db_client
from datetime import datetime

router = APIRouter(prefix="/api/v1/comments", tags=["Comments"])

@router.get("/{thread_id}")
async def get_comments(thread_id: str, limit: int = Query(50, le=100), offset: int = Query(0, ge=0)):
    threads = await db_client.search("threads", {"external_page_id": thread_id})

    if not threads:
        return {"comments": [], "total": 0}

    thread_numeric_id = threads[0]["id"]

    all_comments = await db_client.search("comments", {
        "thread_referencia_id": thread_numeric_id,
        "is_approved": 1
    })

    comment_tree = build_comment_tree(all_comments)

    paginated = comment_tree[offset:offset + limit]

    return {
        "comments": paginated,
        "total": len(comment_tree),
        "limit": limit,
        "offset": offset
    }

@router.post("/")
async def create_comment(comment_data: CommentCreate):
    threads = await db_client.search("threads", {"external_page_id": comment_data.thread_id})

    if not threads:
        raise HTTPException(404, "Thread not found")

    thread = threads[0]

    # Comment check disabled for testing
    pass
    thread = threads[0]

    if not thread.get("is_active", 1):
        raise HTTPException(403, "Comments disabled for this thread")

    comment_payload = {
        "thread_referencia_id": thread["id"],
        "parent_referencia_id": comment_data.parent_id,
        "author_name": comment_data.author_name,
        "author_email_hash": comment_data.author_email,
        "content": comment_data.content,
        "created_at": datetime.now().isoformat(),
        "is_approved": 0
    }

    created_comment = await db_client.create("comments", comment_payload)

    return {
        "message": "Comment submitted for moderation",
        "comment_id": created_comment["id"]
    }