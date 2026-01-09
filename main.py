from fastapi import FastAPI
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from starlette import status

app = FastAPI()
# 1. Setup (Engine, Base, Session)
DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(DATABASE_URL)
Base = declarative_base()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# 2. Define the Model
class Post(Base):
    __tablename__ = "posts"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String),
    email = Column(String),
    message = Column(String, index=True)
Base.metadata.create_all(bind=engine)

@app.post("/posts", status_code=status.HTTP_201_CREATED)
# Create tables
# 3. The "POST" (insert) function
def create_new_post(post_name: str, post_email: str,post_message:str):
    db = SessionLocal()
    try:
        # Create a new model instance
        new_post = Post(name=post_name, email=post_email,message=post_message)

        # Add the new instance to the session
        db.add(new_post)

        # Commit the transaction
        db.commit()

        # Refresh the instance to get auto-generated fields (like ID)
        db.refresh(new_post)

        return new_post
    except Exception as e:
        db.rollback()  # Rollback on error
        raise e
    finally:
        db.close()


# Example Usage
created_post = create_new_post("My First Post", "This is the content of my first post.","hi heelloo")
print(f"Created post with ID: {created_post.id}")
