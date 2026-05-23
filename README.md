<<<<<<< HEAD
Data Quality Monitoring & Alert System
Overview

A Python and PostgreSQL based system that monitors transactional data quality by evaluating governance metrics and generating automated reports and alerts.

The project focuses on data reliability, control, and compliance readiness in finance-style data workflows.

What It Does

Extracts recent transactions from PostgreSQL

Calculates data quality metrics

Compares metrics against defined thresholds

Generates automated reports and alerts

Data Quality Checks

Duplicate transaction IDs

Null value percentage

Negative balance percentage

Each metric is evaluated as PASS / FAIL based on thresholds.

Tech Stack

Python

PostgreSQL

pandas, psycopg2

Output

quality_report.csv – metric results and status

alert_log.txt – generated only when thresholds fail

Run the Project
pip install -r requirements.txt
python -m src.main
=======
# data-quality-monitor
>>>>>>> fcc9555b9e6707c80c7d0845fa590452162a98f1
