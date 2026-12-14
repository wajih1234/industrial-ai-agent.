from typing import Annotated

from langchain_core.tools import tool
from langgraph.prebuilt import InjectedState

from tools.data_loader import load_dataset

LABEL_COLUMN = "label"


@tool
def calculate_quality_metrics(
    dataset_id: Annotated[str, InjectedState("dataset_id")],
) -> dict:
    """Calculate production quality metrics.

    Use this tool when the user asks about:
    - Defect rate
    - Conforming products
    - Defective products
    - Quality performance
    """
    try:
        df = load_dataset(dataset_id)
    except FileNotFoundError:
        return {"error": "Dataset not found"}

    if LABEL_COLUMN not in df.columns:
        return {"error": f"Label column '{LABEL_COLUMN}' not found in the dataset"}

    total = len(df)
    if total == 0:
        return {"error": "The dataset is empty"}

    defective = int((df[LABEL_COLUMN] == 1).sum())
    conforming = int((df[LABEL_COLUMN] == -1).sum())

    return {
        "total": total,
        "conforming": conforming,
        "defective": defective,
        "defect_rate_pct": round(defective / total * 100, 2),
    }