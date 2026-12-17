from typing import Annotated

from langchain_core.tools import tool
from langgraph.prebuilt import InjectedState

from tools.data_loader import load_dataset

MAX_LISTED = 10


@tool
def profile_dataset(
    dataset_id: Annotated[str, InjectedState("dataset_id")],
) -> dict:
    """Describe the dataset: size, completeness and usefulness of the variables.

    Use this tool when the user asks about:
    - Whether the data is complete or reliable
    - The number of rows or variables
    - Missing values
    - Variables that never change
    """
    try:
        df = load_dataset(dataset_id)
    except FileNotFoundError:
        return {"error": "Dataset not found"}

    if df.empty:
        return {"error": "The dataset is empty"}

    missing_pct = (df.isna().mean() * 100).sort_values(ascending=False)
    missing_pct = missing_pct[missing_pct > 0]

    constant_columns = [str(c) for c in df.columns if df[c].nunique(dropna=True) <= 1]

    return {
        "rows": len(df),
        "columns": df.shape[1],
        "column_names": [str(c) for c in df.columns[:100]],
        "duplicate_rows": int(df.duplicated().sum()),
        "missing_cells_pct": round(float(df.isna().sum().sum() / df.size * 100), 2),
        "top_missing_columns": [
            {"column": str(col), "missing_pct": round(float(pct), 2)}
            for col, pct in missing_pct.head(MAX_LISTED).items()
        ],
        "constant_columns_count": len(constant_columns),
        "constant_columns": constant_columns[:MAX_LISTED],
    }