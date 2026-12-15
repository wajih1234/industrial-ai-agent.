from typing import Annotated

from langchain_core.tools import tool
from langgraph.prebuilt import InjectedState

from tools.data_loader import load_dataset

LABEL_COLUMN = "label"
MAX_FACTORS = 20


@tool
def find_defect_factors(
    dataset_id: Annotated[str, InjectedState("dataset_id")],
    top_n: int = 10,
) -> dict:
    """Find the variables most associated with defective products.

    Use this tool when the user asks about:
    - Which variables or parameters are linked to defects
    - What to investigate first to understand failures
    Do not use it for the defect rate or for specific products.
    """
    try:
        df = load_dataset(dataset_id)
    except FileNotFoundError:
        return {"error": "Dataset not found"}

    if LABEL_COLUMN not in df.columns:
        return {"error": f"Label column '{LABEL_COLUMN}' not found in the dataset"}

    defective = df[df[LABEL_COLUMN] == 1]
    conforming = df[df[LABEL_COLUMN] == -1]
    if defective.empty:
        return {"error": "No defective products in the dataset"}
    if conforming.empty:
        return {"error": "No conforming products in the dataset"}

    features = df.select_dtypes(include="number").drop(columns=[LABEL_COLUMN])
    spread = features.std()
    spread = spread.where(spread > 0)  # constant columns become NaN and are ignored

    gap = defective[features.columns].mean() - conforming[features.columns].mean()
    scores = (gap.abs() / spread).dropna().sort_values(ascending=False)

    top_n = max(1, min(top_n, MAX_FACTORS))
    factors = [
        {
            "variable": str(col),
            "score": round(float(scores[col]), 2),
            "defective_mean": round(float(defective[col].mean()), 2),
            "conforming_mean": round(float(conforming[col].mean()), 2),
        }
        for col in scores.head(top_n).index
    ]

    return {
        "top_factors": factors,
        "note": "Association only, not proof of causation.",
    }