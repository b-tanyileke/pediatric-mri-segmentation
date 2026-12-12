"""Summarize aggregate BraTS-PEDs validation metrics without patient data."""
import csv
from pathlib import Path
from statistics import mean

with Path(__file__).with_name("results.csv").open(encoding="utf-8-sig", newline="") as source:
    rows = list(csv.DictReader(source))

for model in ("four-modality", "three-modality"):
    regions = {r["region"]: r for r in rows if r["model"] == model}
    scores = [float(regions[key]["mean_dice"]) for key in ("ET", "NET", "CC", "ED")]
    print(f"{model} | macro Dice {mean(scores):.3f}")
    for key, row in regions.items():
        absent = 52 - int(row["positive_cases"])
        if absent:
            print(f"  {key} false positives among absent cases {row['negative_false_positive']}/{absent}")
