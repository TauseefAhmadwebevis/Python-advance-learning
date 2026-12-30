from fastapi import FastAPI

app = FastAPI()


# Main Route for Home or index page route
@app.get("/")
def home():
  return {"message": "Hello 1st FASTAPI with VENV heheh"} 

# ABout Page Route
@app.get("/about")
def home():
  return {"message": "About Us Page"} 

# Users Page Route
@app.get("/users")
def home():
  return {
    "users": ["Tauseef","Muneeb","Ahtisham"]
  } 

