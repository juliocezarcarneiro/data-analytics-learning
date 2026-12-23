# E-Commerce Customer Analytics

Who are a UK online store's best customers, and which products do people buy together?

**Status:** in progress.

![Customer retention heatmap](images/customer_retention_heatmap.png)

## What I did

1. **Cleaned** 541,909 transactions from December 2010 to December 2011 (`notebooks/01_data_exploration.ipynb`).
2. **Segmented** 4,338 customers by how recently, how often and how much they buy, known as RFM (`notebooks/02_customer_segmentation.ipynb`).
3. **Looked** at which products are bought together and built first product recommendations (`notebooks/03_purchase_patterns.ipynb` and `notebooks/04_recommendation_analysis.ipynb`).

## What I found so far

1. **Revenue:** £8.9 million across 4,338 customers.
2. **Champions matter most:** the top segments bring in 67.9% of revenue. A Champion spends £7,491 on average.
3. **Biggest group:** Lost Customers, at 24.2% of all customers, a clear target for win back offers.
4. **Most popular product:** the White Hanging Heart T-Light Holder, bought 2,028 times.

The summaries behind these numbers are in `results/`.

## How to run

Download the data using the links in `data/README.MD`, install the libraries in `requirement.txt`, then run the notebooks in order.

## Tools

Python, pandas, Matplotlib, seaborn, mlxtend

## Sources

Online Retail II dataset from UCI.

## Contact

**Julio Carneiro** · Data Analyst · Toronto, ON
[LinkedIn](https://www.linkedin.com/in/juliocezarcarneiro/) · [Portfolio](https://github.com/juliocezarcarneiro) · [Email](mailto:juliocezarcarneiro@outlook.com)
