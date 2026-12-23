# Crypto Market Clustering

Can price movements alone sort cryptocurrencies into groups that behave alike?

## What I did

1. **Scaled** seven price change measures, from 24 hours to one year, for each coin.
2. **Clustered** the coins with K-Means, using the elbow method to choose the number of groups.
3. **Reduced** the data to three principal components with PCA and clustered again.

## What I found

1. **Original data:** the elbow method pointed to 6 clusters.
2. **With PCA:** three components kept 89.5% of the information, and the best number of clusters dropped to 4.
3. **Takeaway:** using fewer features made the groups tighter and easier to read, with little information lost.

The notebook is `Crypto_Clustering.ipynb`.

## Tools

Python, pandas, scikit-learn, hvPlot

## Contact

**Julio Carneiro** · Data Analyst · Toronto, ON
[LinkedIn](https://www.linkedin.com/in/juliocezarcarneiro/) · [Portfolio](https://github.com/juliocezarcarneiro) · [Email](mailto:juliocezarcarneiro@outlook.com)
