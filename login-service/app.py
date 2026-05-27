from fastapi import FastAPI

app=FastAPI()

@app.get("/health")
def health():
    return {"status":"UP"}

@app.post("/login")
def login():

    return {
        "message":"Login Success"
    }