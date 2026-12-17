from typing import Annotated

from langchain_core.tools import tool
from langgraph.prebuilt import InjectedState

from tools.data_loader import load_dataset, split_labels

MAX_FACTORS = 20
ID_COLUMNS = {"id", "product_id", "identifiant"}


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

    column, defective_mask, conforming_mask = split_labels(df)
    if column is None:
        return {"error": "No label column found (expected 'label' or 'Response')"}

    defective = df[defective_mask]
    conforming = df[conforming_mask]
    if defective.empty:
        return {"error": "No defective products in the dataset"}
    if conforming.empty:
        return {"error": "No conforming products in the dataset"}

    features = df.drop(columns=[column]).select_dtypes(include="number")
    features = features.drop(
        columns=[c for c in features.columns if str(c).strip().lower() in ID_COLUMNS]
    )
    if features.empty:
        return {"error": "No numeric variables to analyze"}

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