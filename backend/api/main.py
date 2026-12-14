import uuid
from pathlib import Path
from pydantic import BaseModel

from agents.graph import graph
from fastapi import FastAPI, File, HTTPException, UploadFile

app = FastAPI()

DATA_DIR = Path("data")


@app.get("/")
def home():
    return {"message": "IndustrialAI backend is running"}


@app.post("/datasets")
async def upload_dataset(file: UploadFile = File(...)):
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="The file must be a CSV")

    dataset_id = str(uuid.uuid4())
    content = await file.read()
    (DATA_DIR / f"{dataset_id}.csv").write_bytes(content)

    return {"dataset_id": dataset_id, "filename": file.filename}


class ChatRequest(BaseModel):
    message: str
    dataset_id: str


@app.post("/chat")
def chat(request: ChatRequest):
    result = graph.invoke(
        {"messages": [("user", request.message)], "dataset_id": request.dataset_id},
        {"recursion_limit": 10},
    )
    return {"answer": result["messages"][-1].content}