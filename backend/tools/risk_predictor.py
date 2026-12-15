from typing import Annotated

from langchain_core.tools import tool
from langgraph.prebuilt import InjectedState


@tool
def predict_risk(
    dataset_id: Annotated[str, InjectedState("dataset_id")],
    top_n: int = 10,
) -> dict:
    """Rank products by their risk of being defective, using the trained model.

    Use this tool when the user asks about:
    - Which products to inspect first
    - Which products are most at risk
    - The probability that a product is defective
    Do not use it for the overall defect rate or for variables.
    """
    # MOCK: fake results, to be replaced when the trained model is available
    products = [
        {"product_id": "812", "risk_score": 0.87},
        {"product_id": "455", "risk_score": 0.81},
        {"product_id": "203", "risk_score": 0.74},
    ]
    selected = products[: max(1, top_n)]
    return {
        "warning": (
            "TEST DATA: these products are invented examples. "
            "No trained model is connected yet. "
            "Do not present them as real predictions."
        ),
        "returned_count": len(selected),
        "top_risky_products": selected,
        "note": "Scores are estimates from a model, not certainties.",
    }