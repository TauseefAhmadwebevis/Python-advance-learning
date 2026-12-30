from fastapi import FastAPI

app = FastAPI()

@app.get("/")

def home():
  return {"message": "Hello 1st FASTAPI with VENV"}