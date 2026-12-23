![Analytics Training Archive](assets/banner.svg)

# Analytics Training Archive

**All my work from the University of Toronto Data Analytics Bootcamp, in the order I learned it: Excel, Python, SQL, ETL, web scraping, NoSQL, dashboards, big data and machine learning.**

> For finished, business focused case studies, start with my **[portfolio](https://github.com/juliocezarcarneiro)**. This repo shows the foundations behind them.

---

## Projects by skill

| Skill | Project | What it answers | Tools |
|---|---|---|---|
| Excel | [Stock Performance Analysis](spreadsheets/bootcamp/stock-analysis) | Which stocks gained, lost and traded the most each quarter | Excel, VBA |
| Python | [PyBank and PyPoll](python/bootcamp/python-challenge) | How a company's profit changed over 86 months, and who won a 369,711 vote election | Python |
| Python | [School District Performance](python/bootcamp/pandas-challenge) | Which schools score highest, and whether school size and budget matter | pandas |
| Python | [Clinical Trial Drug Analysis](python/bootcamp/matplotlib-challenge) | How tumour volume responds to each drug regimen | pandas, Matplotlib |
| Python | [Weather vs Latitude](python/bootcamp/python-api-challenge) | How temperature, humidity, cloud cover and wind change with latitude | Python, OpenWeatherMap API, Geoapify API |
| SQL | [Employee Database Analysis](sql/bootcamp/employee-database-analysis) | Data model, schema and SQL queries for a company's employee records | PostgreSQL |
| SQL | [Hawaii Climate API](sql/bootcamp/sqlalchemy-challenge) | Rainfall and temperature trends, served through a small Flask API | SQLAlchemy, SQLite, Flask |
| ETL | [Crowdfunding ETL Pipeline](etl/bootcamp/crowdfunding-etl-pipeline) | Moves crowdfunding data from Excel into a clean PostgreSQL database | pandas, PostgreSQL |
| Web scraping | [Mars Data Collection](web-scraping/bootcamp/mars-data-collection) | Scrapes news and weather tables, then analyzes temperature and pressure on Mars | Splinter, BeautifulSoup, pandas |
| NoSQL | [UK Food Hygiene Analysis](nosql/bootcamp/nosql-challenge) | Which establishments have the worst hygiene ratings, and where they are | MongoDB, pandas |
| Dashboards and maps | [Biodiversity Dashboard](dashboards/bootcamp/belly-button-challenge) | Interactive charts of bacteria found in volunteers' samples | JavaScript, D3, Plotly |
| Dashboards and maps | [Earthquake Map](dashboards/bootcamp/leaflet-challenge) | Live map of the past week's earthquakes by size and depth | JavaScript, Leaflet |
| Big data | [Home Sales Analysis](big-data/bootcamp/home-sales-analysis) | Home price metrics by features and build year, with caching and partitioning tests | PySpark, SparkSQL |
| Machine learning | [Crypto Market Clustering](machine-learning/bootcamp/CryptoClustering) | Groups cryptocurrencies by price behaviour | scikit-learn, K-Means, PCA |
| Machine learning | [Loan Credit Risk Classification](machine-learning/bootcamp/credit-risk-classification) | Predicts healthy and high risk loans for a lender | scikit-learn, logistic regression |
| Machine learning | [Nonprofit Funding Success Predictor](machine-learning/bootcamp/deep-learning-challenge) | Predicts which funding applications will succeed | TensorFlow, XGBoost |

## Work in progress

| Project | What it answers | Status |
|---|---|---|
| [E-Commerce Customer Analytics](projects-in-progress/e-commerce-conversion-analytics) | Customer segments and products bought together in 500k+ retail transactions (RFM, market basket) | In progress |
| [Automated Sales Reporting](projects-in-progress/automated-sales-reporting-system) | A daily sales briefing that builds itself as HTML, PDF and email | About 40% done |
| [Employee Attrition Analysis](projects-in-progress/employee-attrition-analysis) | What drives employees to leave | In progress |

## How to run a project

Each folder is self contained. Open its README, install the libraries it lists, then:

```bash
jupyter notebook
```

Projects that call an API read keys from a local `api_keys.py`, which is never committed. Copy `api_keys.example.py` and add your own keys.

## Contact

**Julio Carneiro** · Data Analyst · Toronto, ON
[LinkedIn](https://www.linkedin.com/in/juliocezarcarneiro/) · [Portfolio](https://github.com/juliocezarcarneiro) · [Email](mailto:juliocezarcarneiro@outlook.com)
