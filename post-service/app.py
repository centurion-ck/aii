from fastapi import FastAPI

app=FastAPI()

posts=[]

@app.post("/post")
def create():

    posts.append(
        "content"
    )

    return {
        "message":"Post Created"
    }

@app.get("/posts")
def get():

    return posts