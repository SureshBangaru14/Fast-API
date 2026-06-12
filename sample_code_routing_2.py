from fastapi import FastAPI
import pandas as pd

app= FastAPI()


@app.get("/")
def demo():
    return {"message": "Hello API"}


@app.get("/employee")
def employee():
    return {"S.NO": [1, 2], "Name":["Suresh", "Bhargav"]}