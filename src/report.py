import os
import pandas as pd
from datetime import datetime

def generate_reports(metrics):
    os.makedirs("output", exist_ok=True)

    report_rows = []
    alerts = []

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for metric in metrics:
        report_rows.append({
            "timestamp": timestamp,
            "metric": metric["name"],
            "value": metric["value"],
            "threshold": metric["threshold"],
            "status": metric["status"]
        })

        if metric["status"] == "FAIL":
            alerts.append(
                f"[{timestamp}] ALERT: {metric['name']} = {metric['value']} (Threshold: {metric['threshold']})"
            )

    # Save quality report
    report_df = pd.DataFrame(report_rows)
    report_df.to_csv("output/quality_report.csv", index=False)

    # Save alert log only if alerts exist
    if alerts:
        with open("output/alert_log.txt", "a") as f:
            for alert in alerts:
                f.write(alert + "\n")