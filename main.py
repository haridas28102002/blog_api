from typing import Optional
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get('/')
def index():
    return {"data": "hellow world"}
 
@app.get('/blog')
def blogs(published: bool = True, limit : int = 10, sort: Optional[str] = None):
    if published:
        return {"data": f"{limit} published blogs from db"}
    else:
        return {"data": f"{limit} blogs from db"}

@app.get('/blog/unpublished')
def unpublished():
    return {"data": "All unpublished blogs"}    

@app.get('/blog/{id}')
def show_blog(id: int):
    return {"data": {"id": id, "title": "Blog title"}}



@app.get('/blog/{id}/comments')
def show_comments(id: int,limit: int = 10):
    return {"data": {"id": id, "comments": ["comment1", "comment2"]}}

class Blog(BaseModel):
    title: str
    body: str
    published: Optional[bool]

@app.post('/blog')
def create_blog(blog: Blog):
    return {"data": f"Blog is created with title as {blog.title}"}