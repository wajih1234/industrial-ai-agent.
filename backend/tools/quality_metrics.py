from typing import Annotated

from langchain_core.tools import tool
from langgraph.prebuilt import InjectedState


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
    # MOCK: fake numbers, to be replaced by the real calculation
    return {
        "total": 1567,
        "conforming": 1463,
        "defective": 104,
        "defect_rate_pct": 6.64,
    }