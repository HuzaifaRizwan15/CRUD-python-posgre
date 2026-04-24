from fastapi import FastAPI
from schemas import Person

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}