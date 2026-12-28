# What sells together

A quarter of this shop's customers bring in 71% of its sales, and one in three customers orders only once. Past orders can say what to offer next: suggestions made from them named a product the customer was about to buy 14.3% of the time, against 1.7% for the best sellers.

The data is a year of orders from a UK online gift shop, many of them from shops that buy to resell.

![Share of sales by customer group](images/customer-groups.png)

## What I would do

1. **Win the second order.** 645 customers placed their first order in the last 90 days and have not come back yet. Of the new customers I could follow, 40% returned within 90 days and 61% within 180, so the offer belongs in the first three months.
2. **Call 69 people.** They ordered five times or more and have been quiet for over 90 days. They spent £149,000 in the year, half of them more than £1,600 each. That is a phone call, not a campaign.
3. **Show what goes with it.** Put the five suggestions on the product page. Many are the same item in another colour, so offer the set.
4. **Be ready by September.** An average trading day in autumn sells about 70% more than one in spring.

![Share of customers who go on to the next order](images/next-order.png)

![Sales on an average trading day](images/sales-per-day.png)

## The suggestions page

`docs/index.html` is a page where you pick one of 1,003 products and see what customers buy with it.

```bash
python -m http.server -d docs
```

Then open http://localhost:8000.

## How the suggestions were tested

Pairs were learned from the orders before October 2011. In each of the 3,729 orders after that with 2 to 30 products, one product was hidden and the list had three guesses. The best sellers got the same three guesses. 14.3% is a test on past orders, not extra sales. Only a trial on the live site can show those.

## How the data was cleaned

| Step | Rows |
|---|---:|
| Rows in the file | 541,909 |
| Exact copies of another row | −5,268 |
| Cancellation rows | −9,251 |
| Sales that were later cancelled in full | −2,882 |
| Stock corrections and items with no price | −2,511 |
| Postage, fees and other codes that are not products | −2,311 |
| Product sales kept | 519,686 |
| Of these, with a customer number | 388,332 |

The fourth line matters most. The largest order in the file, 80,995 paper birds for £168,470, was cancelled minutes later, and without this step it stays in the sales.

Customer findings use the 388,332 rows with a customer number, 85% of the £9.8 million sold. Product pairs use all orders with up to 50 products.

## The customer groups

| Group | Rule | Customers | Share of sales |
|---|---|---:|---:|
| Regular | Five orders or more, the last in the past 90 days | 1,020 | 71% |
| Building the habit | Two to four orders, the last in the past 90 days | 1,211 | 15% |
| Came back, then stopped | Two to four orders, quiet for over 90 days | 522 | 5% |
| One order, long ago | One order, over 90 days ago | 857 | 3% |
| New, one order | One order in the past 90 days | 645 | 3% |
| Regular, gone quiet | Five orders or more, quiet for over 90 days | 69 | 2% |

## Correction

The first version, now in `archive/first-version`, scored customers from 1 to 5 and left a quarter of them with no group name, and it counted the cancelled orders as sales. These groups replace it.

## Run it

Download the data with the link in `data/README.md`, then:

```bash
pip install -r requirements.txt
python src/analysis.py
```

It takes about a minute and writes every number on this page to `results/`.

## Contact

Julio Carneiro · Data Analyst · Toronto, ON
[LinkedIn](https://www.linkedin.com/in/juliocezarcarneiro/) · [Portfolio](https://github.com/juliocezarcarneiro) · [Email](mailto:juliocezarcarneiro@outlook.com)
