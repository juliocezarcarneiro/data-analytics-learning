# Home Sales Analysis

What drives home prices, and how much faster do queries run with caching and partitioning?

## What I did

Loaded a large home sales file into PySpark and used SparkSQL to answer:

1. The average price of four bedroom homes by year sold.
2. The average price of three bedroom, three bathroom homes by year built.
3. The same, for two floor homes of 2,000 square feet or more.
4. The average price by view rating, for homes of $350,000 or more.

Then I cached the table, and wrote the data to Parquet partitioned by year built, to compare query times.

## What I found

The view rating query took 0.68 seconds on the plain table, 0.31 seconds once cached, and 0.24 seconds on the partitioned Parquet data. That's about three times faster.

## How to run

Open `Home_Sales.ipynb` in Jupyter or Google Colab. The notebook reads the data straight from the bootcamp's AWS S3 link.

## Tools

PySpark, SparkSQL, Parquet

## Sources

Apache Spark PySpark and Spark SQL documentation. Dataset from edX Boot Camps.

## Contact

**Julio Carneiro** · Data Analyst · Toronto, ON
[LinkedIn](https://www.linkedin.com/in/juliocezarcarneiro/) · [Portfolio](https://github.com/juliocezarcarneiro) · [Email](mailto:juliocezarcarneiro@outlook.com)
