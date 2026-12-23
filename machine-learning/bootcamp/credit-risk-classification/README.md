# Loan Credit Risk Classification

Can a simple model spot high risk loans before a lender approves them?

## What I did

Trained a logistic regression model on 77,536 past loans from a peer to peer lender, using loan size, interest rate, income, debt to income ratio, number of accounts, negative marks and total debt. Only 3.2% of the loans were high risk, so I checked precision and recall for that group, not just overall accuracy.

## What I found

| Loan type | Precision | Recall |
|---|---:|---:|
| Healthy | 1.00 | 1.00 |
| High risk | 0.87 | 0.94 |

Overall accuracy was 99%. The model catches 94% of high risk loans, and 87% of the loans it flags really are high risk. That makes it a solid first filter, with a person reviewing the flagged loans.

The notebook is `Credit_Risk/credit_risk_classification.ipynb`, and the data is in `Resources/`.

## Tools

Python, pandas, scikit-learn

## Contact

**Julio Carneiro** · Data Analyst · Toronto, ON
[LinkedIn](https://www.linkedin.com/in/juliocezarcarneiro/) · [Portfolio](https://github.com/juliocezarcarneiro) · [Email](mailto:juliocezarcarneiro@outlook.com)
