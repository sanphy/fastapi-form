from sqlalchemy.orm import Session
from models import Post
from starlette import status
from fastapi import HTTPException


def create_new_post(post_name: str, post_email: str, post_message: str, db: Session):
    try:
        # Create new post instance
        new_post = Post(
            name=post_name,
            email=post_email,
            message=post_message
        )

        # Add to session
        db.add(new_post)
        db.commit()
        db.refresh(new_post)

        return new_post

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
