import uuid
from pathlib import Path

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