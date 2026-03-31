from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# ------------------ Models ------------------
class Greeting(BaseModel):
    name: str
    price: float

class User(BaseModel):
    username: str
    age: int


# ------------------ Routes ------------------

@app.get("/")
def home():
    return {"message": "Server working"}

@app.get("/about")
def about():
    return {"message": "This is a simple API built with FastAPI."}

@app.get("/greet")
def greet():
    return {"greeting": "Hello, welcome to FastAPI!"}

@app.get("/greet/{name}")
def greet_name(name: str):
    return {"greeting": f"Hello, {name}! Welcome to FastAPI!"}

@app.get("/square/{num}")
def square(num: int):
    return {
        "number": num,
        "square": num * num
    }

@app.post("/items")
def create_item(item: Greeting):
    return {
        "message": f"Item '{item.name}' is ordered!",
        "price": item.price
    }

@app.post("/users")
def create_user(user: User):
    return {
        "username": user.username,
        "age": user.age,
        "message": "User created successfully"
    }