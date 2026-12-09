from fastapi import FastAPI

# create object
app = FastAPI()

# used get api
@app.get("/")
def home():     
    return {"message": "Hello world!"}