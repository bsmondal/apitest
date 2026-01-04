from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello FastAPI!"}

@app.get("/health")
def health_check():
    return {"status": "OK"}

@app.get("/add")
def add(a: int, b: int):
    return {"result": a + b}
