"""Day 02 - Score the saved classification results against the ground truth.

Run from the day-02 folder:
    python evaluate.py
"""
import csv
import json

ALLOWED = {"Billing", "Technical Support", "Account Access", "Shipping", "Refund"}
REQUIRED_KEYS = {"ticket_id", "category", "reason"}


def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def routing_score(truth, predictions):
    labels = {row["ticket_id"]: row["ground_truth_label"] for row in truth}
    hits = sum(1 for row in predictions if row["predicted_category"] == labels[row["ticket_id"]])
    return hits, len(predictions)


def json_score(path):
    with open(path, encoding="utf-8") as f:
        items = json.load(f)
    valid = sum(
        1
        for item in items
        if set(item) == REQUIRED_KEYS
        and all(isinstance(v, str) for v in item.values())
        and item["category"] in ALLOWED
    )
    return valid, len(items)


def show(name, hits, total):
    print(f"{name:<12}: {hits}/{total} ({hits / total:.0%})")


def main():
    truth = read_csv("test_tickets.csv")
    print("=== Day 02 evaluation ===")
    show("Zero-shot", *routing_score(truth, read_csv("zero_shot_results.csv")))
    show("Few-shot", *routing_score(truth, read_csv("few_shot_results.csv")))
    show("Valid JSON", *json_score("json_results.json"))


if __name__ == "__main__":
    main()
