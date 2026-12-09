from fastapi import FastAPI

# create object
app = FastAPI()

# used get api
@app.get("/")
def home():     
    return {"message": "Hello world!"}

@app.get("/About")
def about():
    return {"message": "Welcome to about page"}

@app.get("/Student")
def std():
    return {"name": "pradip",
            "age": 19,
            "address": "kathmandu"
            }

@app.get("/Products")
def product():
    return {
        "Product_name": "Laptop",
        "Product_brand": "Lenovo",
        "Product_size": "1500*1400"


    }
