
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello():
    return {"message": "Hello FastAPI"}


@app.get("/hello")
def hello():
    return {"message": "Good morning FastAPI"}