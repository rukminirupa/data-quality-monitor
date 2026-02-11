from src.extract import extract_transactions
from src.checks import (
    check_duplicates,
    check_null_percentage,
    check_negative_balance
)
from src.thresholds import THRESHOLDS
from src.report import generate_reports


def evaluate(metric_name, value):
    threshold = THRESHOLDS[metric_name]

    if metric_name == "duplicate_count":
        status = "PASS" if value == threshold else "FAIL"
    else:
        status = "PASS" if value <= threshold else "FAIL"

    return threshold, status


if __name__ == "__main__":
    print("Running Data Quality Monitor...")

    df = extract_transactions()

    raw_metrics = {
        "duplicate_count": check_duplicates(df),
        "null_percentage": check_null_percentage(df),
        "negative_balance_percentage": check_negative_balance(df)
    }

    metrics = []

    print("\nDATA QUALITY REPORT")
    print("--------------------")

    for name, value in raw_metrics.items():
        threshold, status = evaluate(name, value)

        metrics.append({
            "name": name,
            "value": value,
            "threshold": threshold,
            "status": status
        })

        print(f"{name}: {value} (Threshold: {threshold}) → {status}")

    generate_reports(metrics)

    print("\nMonitoring completed.")