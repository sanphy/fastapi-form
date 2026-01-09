from sqlalchemy import Column, Integer, String
from database import Base


class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)  # Fixed syntax error (removed comma)
    email = Column(String, index=True)
    message = Column(String, index=True)
