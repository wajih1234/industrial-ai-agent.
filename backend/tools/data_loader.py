from pathlib import Path
import unicodedata
from numbers import Number
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_dataset(dataset_id: str) -> pd.DataFrame:
    path = DATA_DIR / f"{dataset_id}.csv"
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {dataset_id}")
    return pd.read_csv(path)
LABEL_CANDIDATES = {"label", "response", "reponse", "cible", "target", "qualite"}
DEFECTIVE_VALUES = {
    "1", "defectueux", "defectueuse", "non conforme", "non-conforme",
    "nonconforme", "nok", "ko", "fail", "defective",
}
CONFORMING_VALUES = {"0", "-1", "conforme", "ok", "pass", "good"}


def _norm(value):
    """Lowercase, no accents, and 1.0 becomes '1'."""
    if isinstance(value, Number) and float(value).is_integer():
        return str(int(value))
    text = unicodedata.normalize("NFKD", str(value))
    return text.encode("ascii", "ignore").decode().strip().lower()


def split_labels(df):
    """Find the label column and return (column, defective_mask, conforming_mask).

    Works with 1/0/-1 and with French or English words
    (Conforme, Non conforme, OK, NOK...). Returns (None, None, None)
    if no label column exists.
    """
    for col in df.columns:
        if _norm(col) in LABEL_CANDIDATES:
            mapping = {v: _norm(v) for v in df[col].unique()}
            values = df[col].map(mapping)
            return col, values.isin(DEFECTIVE_VALUES), values.isin(CONFORMING_VALUES)
    return None, None, None