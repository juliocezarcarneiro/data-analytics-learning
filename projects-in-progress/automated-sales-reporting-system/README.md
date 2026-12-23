# Automated Sales Reporting

Can a daily sales briefing build and send itself, with alerts when a region or product falls behind?

**Status:** in progress, about 40% done.

## What's built so far

1. **Data exploration:** `data-exploration.ipynb`, on the sample data in `data/`.
2. **Data checks and alerts:** `Utils/data_validation.ipynb` and `Utils/alerting.ipynb`.
3. **Scheduling:** an Airflow workflow in `dags/operational_monitoring_dag.ipynb`.
4. **Report:** a first daily report, `reports/daily_report.html`, and a dashboard draft in `dashboard/app.ipynb`.

## Still to do

Daily runs on a schedule, PDF and email delivery, and Slack alerts.

## Tools

Python, pandas, SQLAlchemy, SQLite, Airflow, Jinja2

## Contact

**Julio Carneiro** · Data Analyst · Toronto, ON
[LinkedIn](https://www.linkedin.com/in/juliocezarcarneiro/) · [Portfolio](https://github.com/juliocezarcarneiro) · [Email](mailto:juliocezarcarneiro@outlook.com)
