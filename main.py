from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
# Create a FastAPI app
app = FastAPI()

#A simple data model for a post
class Post(BaseModel):
    title: str
    content: str
    author: str = "Anonymous"

#A temporary "database"
posts = {}

#create a post
@app.post("/posts")
def create_post(post: Post):
    post_id = len(posts) + 1   
    posts[post_id] = post      
    return {
        "message": "Post created!",
        "post_id": post_id,
        "post": post
    }

#READ one post (GET)
@app.get("/posts/{post_id}")
def read_post(post_id: int):
    if post_id not in posts:
        raise HTTPException(status_code=404, detail="Post not found")
    return {
        "post_id": post_id,
        "post": posts[post_id]
    }

#UPDATE a post (PUT)
@app.put("/posts/{post_id}")
def update_post(post_id: int, post: Post):
    if post_id not in posts:
        raise HTTPException(status_code=404, detail="Post not found")
    posts[post_id] = post
    return {
        "message": "Post updated!",
        "post_id": post_id,
        "post": post
    }

#DELETE a post (DELETE)
@app.delete("/posts/{post_id}")
def delete_post(post_id: int):
    if post_id not in posts:
        raise HTTPException(status_code=404, detail="Post not found")
    del posts[post_id]
    return {
        "message": f"Post {post_id} deleted!"
    }

