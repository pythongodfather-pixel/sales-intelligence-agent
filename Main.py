from fastapi import FastAPI
from pydantic import BaseModel
from agent import run_agent,memory
from rag import run_rag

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

@app.get("/rag")
def rag_endpoint(prompt: Prompt):
    response=run_rag(prompt.text)
    return{"response":response}