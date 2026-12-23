# Crowdfunding ETL Pipeline

How do you turn two messy Excel files into a database you can trust?

## What I did

1. **Extracted** campaign and contact data from `Resources/crowdfunding.xlsx` and `Resources/contacts.xlsx` with pandas.
2. **Transformed** it into four clean tables: category, subcategory, campaign and contacts. That meant splitting columns, fixing data types, creating IDs and splitting full names into first and last names.
3. **Designed** the database in QuickDBD and wrote the schema in `crowdfunding_db_schema.sql`, with primary and foreign keys.
4. **Loaded** the four CSV files into PostgreSQL and checked every table with SELECT queries.

## How to run

1. Run `ETL_Mini_Project_JCarneiro.ipynb` to create the four CSV files in `Resources/`.
2. Create a database called `crowdfunding_db` and run `crowdfunding_db_schema.sql`.
3. Import the CSV files in this order: category, subcategory, contacts, campaign.

## Tools

Python, pandas, PostgreSQL, pgAdmin, QuickDBD

## Sources

QuickDBD, PostgreSQL and pandas documentation, W3Schools on Python string methods. ChatGPT was used for project guidance.

## Contact

**Julio Carneiro** · Data Analyst · Toronto, ON
[LinkedIn](https://www.linkedin.com/in/juliocezarcarneiro/) · [Portfolio](https://github.com/juliocezarcarneiro) · [Email](mailto:juliocezarcarneiro@outlook.com)
