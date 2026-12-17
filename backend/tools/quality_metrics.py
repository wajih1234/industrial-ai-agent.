from typing import Annotated

from langchain_core.tools import tool
from langgraph.prebuilt import InjectedState

from tools.data_loader import load_dataset, split_labels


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

    total = len(df)
    if total == 0:
        return {"error": "The dataset is empty"}

    column, defective_mask, conforming_mask = split_labels(df)
    if column is None:
        return {"error": "No label column found (expected 'label' or 'Response')"}

    defective = int(defective_mask.sum())
    conforming = int(conforming_mask.sum())
    labeled = defective + conforming
    if labeled == 0:
        return {"error": f"Column '{column}' found, but its values are not recognized"}

    result = {
        "total": total,
        "conforming": conforming,
        "defective": defective,
        "defect_rate_pct": round(defective / labeled * 100, 2),
    }
    if labeled < total:
        result["unlabeled"] = total - labeled
    return result