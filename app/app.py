from fastapi import FastAPI
from app.schema import PostCreate
from app.db import get_db_tables, get_async_session, Post
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    await get_db_tables()
    yield


text_posts = {
    1: {"title": "First Post", "content": "This is the first post."},
    2: {"title": "Morning Thoughts", "content": "Starting the day with a fresh mindset."},
    3: {"title": "FastAPI Basics", "content": "Learning how to build APIs using FastAPI."},
    4: {"title": "Debugging Mode", "content": "Fixing bugs one step at a time."},
    5: {"title": "DSA Practice", "content": "Solved a problem on graphs today."},
    6: {"title": "Evening Walk", "content": "A calm walk helps clear the mind."},
    7: {"title": "Project Ideas", "content": "Thinking about building an AI assistant."},
    8: {"title": "Code Refactor", "content": "Improved the structure of my code."},
    9: {"title": "Learning Git", "content": "Understanding commits, branches, and merges."},
    10: {"title": "Weekend Plan", "content": "Will focus on backend development practice."}
}

app = FastAPI(lifespan=lifespan)

@app.get("/posts")
def get_all_posts(limit :int = None):
    if limit is not None:
        return (list(text_posts.values())[:limit])
    return text_posts

@app.get("/posts/{id}")
def get_post(id : int):
    return text_posts.get(id)


@app.post("/posts")
def create_post(post : PostCreate):
    new_post =  {"title":post.title,"content":post.content}
    text_posts[len(text_posts)+1] = new_post
    return new_post

