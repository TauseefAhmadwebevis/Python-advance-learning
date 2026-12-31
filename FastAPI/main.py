from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Class Compnent by Pydantic for Post api DATA Validation
class User(BaseModel):
  name: str
  email: str
  age: int
  phone: int
  address: Address
  
class Address(BaseModel):
  city:str
  country:str
  postalCode:str

# Main Route for Home or index page route
@app.get("/")
def home():
  return {"message": "Hello 1st FASTAPI with VENV heheh"} 

# ABout Page Route
@app.get("/about")
def about():
  return {"message": "About Us Page"} 

# Users Page Route
@app.get("/users")
def users():
  return {
    "users": ["Tauseef","Muneeb","Ahtisham"]
  } 

# ============= now working on dynamic routes ============

@app.get("/products/{product_id}")
def products(product_id:int): 
  return {"product ID": product_id}


# ======== query parametters in FastAPI ROutes ===========

@app.get("/posts")
def posts(handle:str = 'post-handle'):
  return {"Post Handle": handle}

@app.get("/items")
def posts(name:str = None, price:int = 0):
  return {"Name": name, "Price": price}


# ===== post method for learning ====

@app.post("/crate-user")
def create_user(user:User):
  return {
    "Message": "User is Created",
    "data": user
  }