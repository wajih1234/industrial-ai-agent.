from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_dataset(dataset_id: str) -> pd.DataFrame:
    path = DATA_DIR / f"{dataset_id}.csv"
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {dataset_id}")
    return pd.read_csv(path)