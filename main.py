from fastapi import FastAPI

# create object
app = FastAPI()

# used get api
@app.get("/")
def home():     
    return {"message": "Hello world!"}

@app.get("/about")
def about():
    return {"message": "Welcome to about page"}

@app.get("/Student")
def std():
    return {"name": "pradip",
            "age": 19,
            "address": "kathmandu"
            }
