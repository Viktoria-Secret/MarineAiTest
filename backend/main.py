from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "MarineAI Backend is running"}
