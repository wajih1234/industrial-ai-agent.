import uuid
from pathlib import Path
import io
import json
import pandas as pd
from pydantic import BaseModel

from agents.graph import graph
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)
from tools.data_loader import DATA_DIR

@app.get("/")
def home():
    return {"message": "IndustrialAI backend is running"}


ALLOWED_EXTENSIONS = (".csv", ".xlsx")


@app.post("/datasets")
async def upload_dataset(file: UploadFile = File(...)):
    filename = file.filename or ""
    extension = Path(filename).suffix.lower()
    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="The file must be a CSV or XLSX")

    content = await file.read()
    try:
        if extension == ".xlsx":
            df = pd.read_excel(io.BytesIO(content))
        else:
            df = pd.read_csv(io.BytesIO(content))
    except Exception:
        raise HTTPException(status_code=400, detail="The file could not be read")

    if df.empty:
        raise HTTPException(status_code=400, detail="The file is empty")

    dataset_id = str(uuid.uuid4())
    df.to_csv(DATA_DIR / f"{dataset_id}.csv", index=False)

    return {
        "dataset_id": dataset_id,
        "filename": filename,
        "rows": len(df),
        "columns": df.shape[1],
    }

class ChatRequest(BaseModel):
    message: str
    dataset_id: str


@app.post("/chat")
def chat(request: ChatRequest):
    result = graph.invoke(
        {"messages": [("user", request.message)], "dataset_id": request.dataset_id},
        {"recursion_limit": 10},
    )

    tool_results = {}
    for message in result["messages"]:
        if message.type == "tool":
            try:
                tool_results[message.name] = json.loads(message.content)
            except (TypeError, ValueError):
                pass

    return {
        "answer": result["messages"][-1].content,
        "tool_results": tool_results,
    }