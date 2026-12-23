# UK Food Hygiene Analysis

Where should a food magazine send its readers, and which places should it warn them about?

## What I did

1. **Loaded** the UK Food Standards Agency ratings into MongoDB (`NoSQL_setup_starter.ipynb`).
2. **Cleaned** the data: added a new restaurant, removed Dover establishments, and fixed the number and coordinate types.
3. **Queried** it with MongoDB and pandas (`NoSQL_analysis_starter.ipynb`).

## What I found

1. **Worst hygiene:** 123 establishments have a hygiene score of 20, the worst possible.
2. **London:** 99 establishments have a rating of 4 or higher.
3. **Score of 0 by area:** establishments with a perfect hygiene score of 0 are spread across 55 local authorities. Thanet has the most, followed by Greenwich and Maidstone.

## How to run

1. Download `establishments.json` using the link in `Resources/README.md`.
2. Import it into MongoDB:

```bash
mongoimport --db uk_food --collection establishments --file Resources/establishments.json --jsonArray
```

3. Run the setup notebook, then the analysis notebook.

## Tools

MongoDB, PyMongo, pandas

## Sources

UK Food Standards Agency ratings data provided by the bootcamp. ChatGPT was used for project guidance.

## Contact

**Julio Carneiro** · Data Analyst · Toronto, ON
[LinkedIn](https://www.linkedin.com/in/juliocezarcarneiro/) · [Portfolio](https://github.com/juliocezarcarneiro) · [Email](mailto:juliocezarcarneiro@outlook.com)
