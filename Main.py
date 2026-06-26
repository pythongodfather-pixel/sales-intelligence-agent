from fastapi import FastAPI
from pydantic import BaseModel
from agent import run_agent,memory

app=FastAPI()

class Prompt(BaseModel):
    text:str

@app.post("/agent")
def agent_endpoint(prompt:Prompt):
    response=run_agent(prompt.text)

@app.delete("/reset")
def reset():
    memory.clear()
    return {"message":"حافظه پاک شد"}

@app.get("/")
def home():
    return {"message":"Sale INtelligence agent API"}