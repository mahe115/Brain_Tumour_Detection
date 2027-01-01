"""Summarize the committed YOLO bounding-box validation log, not retrain the model."""
import csv
import json
import math
from pathlib import Path

LOG = Path(__file__).resolve().parents[1] / "Perfromance and output images/results.csv"
COLUMNS = {"precision": "metrics/precision(B)", "recall": "metrics/recall(B)",
           "map50": "metrics/mAP50(B)", "map50_95": "metrics/mAP50-95(B)"}

def summarize(path=LOG):
    with Path(path).open(newline="", encoding="utf-8-sig") as file:
        rows = list(csv.DictReader(file))
    if not rows:
        raise ValueError("No recorded epochs")
    epochs = [int(row["epoch"]) for row in rows]
    if epochs != list(range(1, len(rows) + 1)):
        raise ValueError("Epoch records are missing or out of order")
    results = {name: float(rows[-1][col]) for name,col in COLUMNS.items()}
    if not all(math.isfinite(v) and 0 <= v <= 1 for v in results.values()):
        raise ValueError("Detection metrics outside [0,1]")
    return {"epoch": epochs[-1], "validation_box_metrics": results}

if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
