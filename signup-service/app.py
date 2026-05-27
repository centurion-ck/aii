from fastapi import FastAPI

app=FastAPI()

@app.get("/health")
def health():
    return {"status":"UP"}

@app.post("/signup")
def signup():

    return {
        "message":"Signup Success"
    }