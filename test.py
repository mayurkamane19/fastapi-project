from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello_world():
    return {"message": "Hello World"}

@app.get("/mayur_kamane")
def mayur_kamane():
    return {"message": "This is a FastAPI application created by Mayur Kamane"}