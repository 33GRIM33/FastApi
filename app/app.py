from fastapi import FastAPI

text_posts = {1: {"title": "First Post", "content": "This is the first post."}}

app = FastAPI()

@app.get("/posts")
def get_all_posts():
    return text_posts


@app.get("/hello-world")
def hello_world():
    return {"message":"Hello world"}
