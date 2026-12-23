# Hawaii Climate API

What is the weather like in Hawaii, and how do you share it with an app?

![Hawaii climate analysis](image.png)

## What I did

1. **Analyzed** a SQLite database of Hawaii weather stations with SQLAlchemy and pandas: the last 12 months of rainfall and the temperature history of the busiest station.
2. **Built** a Flask API with routes for rainfall, stations, temperature readings, and minimum, average and maximum temperature for any date range.

## What I found

The busiest station, USC00519281, recorded temperatures between 54°F and 85°F, with an average of 71.7°F.

## How to run

```bash
cd SurfsUp
python app.py
```

Then open the address Flask prints to see the list of routes. The analysis is in `SurfsUp/climate_starter.ipynb`.

## Tools

Python, SQLAlchemy, SQLite, Flask, pandas, Matplotlib

## Sources

W3Schools SQL reference, Matplotlib and pandas documentation. ChatGPT was used for SQL help.

## Contact

**Julio Carneiro** · Data Analyst · Toronto, ON
[LinkedIn](https://www.linkedin.com/in/juliocezarcarneiro/) · [Portfolio](https://github.com/juliocezarcarneiro) · [Email](mailto:juliocezarcarneiro@outlook.com)
