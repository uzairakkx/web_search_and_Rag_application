from fastapi import FastAPI
from pydantic import BaseModel
from agent import ask_agent

app = FastAPI()

# Request model
class QueryRequest(BaseModel):
    query: str


# POST API endpoint
@app.post("/ask")
def ask_question(request: QueryRequest):

    response = ask_agent(request.query)

    return {
        "query": request.query,
        "response": response
    }