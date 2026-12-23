# PyBank and PyPoll

Two plain Python scripts, no libraries, that read a CSV and write a short summary.

## PyBank

How did a company's profit change over time?

| Result | Value |
|---|---|
| Months in the data | 86 |
| Net total | $22,564,198 |
| Average monthly change | down $8,311.11 |
| Greatest increase | Aug 2016, $1,862,002 |
| Greatest decrease | Feb 2014, down $1,825,558 |

## PyPoll

Who won the election, and by how much?

| Candidate | Share | Votes |
|---|---:|---:|
| Diana DeGette | 73.812% | 272,892 |
| Charles Casper Stockham | 23.049% | 85,213 |
| Raymon Anthony Doane | 3.139% | 11,606 |

369,711 votes in total. Diana DeGette won.

## How to run

PyPoll needs `election_data.csv`. The download link is in `PyPoll/Resources/README.md`.

```bash
python PyBank/main.py
python PyPoll/main.py
```

Each script writes its summary to the `analysis` folder next to it.

## Contact

**Julio Carneiro** · Data Analyst · Toronto, ON
[LinkedIn](https://www.linkedin.com/in/juliocezarcarneiro/) · [Portfolio](https://github.com/juliocezarcarneiro) · [Email](mailto:juliocezarcarneiro@outlook.com)
