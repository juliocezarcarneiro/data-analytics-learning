# Employee Database Analysis

Can six loose CSV files become one clean database that answers HR questions?

## What I did

1. **Modelled** the data for Pewlett Hackard, a fictional company, as an entity relationship diagram (`ERD/`).
2. **Built** the PostgreSQL schema with primary and foreign keys.
3. **Loaded** the six tables: departments, titles, employees, department assignments, managers and salaries.
4. **Queried** the data: employee details with salary, everyone hired in 1986, department managers, staff in Sales and Development, and how often each last name appears.

The schema and queries are in `EmployeeSQL/pewlett_hackard_db.sql`.

## How to run

1. Create a database called `pewlett_hackard`.
2. Run the table section of `EmployeeSQL/pewlett_hackard_db.sql`.
3. Import the CSV files from `EmployeeSQL/data` in the same order. The download link for `employees.csv` is in `EmployeeSQL/data/README.md`.
4. Run the queries.

## Tools

PostgreSQL, QuickDBD

## Sources

PostgreSQL documentation, Microsoft Docs on key constraints, W3Schools SQL reference. ChatGPT was used for SQL help.

## Contact

**Julio Carneiro** · Data Analyst · Toronto, ON
[LinkedIn](https://www.linkedin.com/in/juliocezarcarneiro/) · [Portfolio](https://github.com/juliocezarcarneiro) · [Email](mailto:juliocezarcarneiro@outlook.com)
