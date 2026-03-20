from fastapi import FastAPI

app = FastAPI(title="FastAPI Starter")

@app.get("/")
def read_root():
    return {"message": "FastAPI is running"}