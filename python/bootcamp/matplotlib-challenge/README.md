# Clinical Trial Drug Analysis

Which drug regimen shrinks tumours in mice the most, and how consistent is it?

## What I did

Merged the study and mouse records for 249 mice, removed a duplicated mouse, built summary statistics for each of 10 regimens, checked four regimens for outliers, and tested the link between mouse weight and tumour size. Everything is in `pymaceuticals_starter.ipynb`.

## What I found

1. **Best results:** Ramicane (40.22) and Capomulin (40.68) had the smallest average tumour volume, and the lowest spread, so they were also the most consistent.
2. **Least predictable:** Ketapril and Naftisol had the widest spread (standard deviation 8.28 and 8.13).
3. **Weight matters:** for Capomulin, heavier mice had larger tumours, with a correlation of 0.88.
4. **Outliers:** only one, mouse c326 on Infubinol.

## Tools

Python, pandas, Matplotlib, SciPy

## Sources

W3Schools and GeeksforGeeks Matplotlib guides, AskPython on mean and standard deviation. ChatGPT was used for coding help.

## Contact

**Julio Carneiro** · Data Analyst · Toronto, ON
[LinkedIn](https://www.linkedin.com/in/juliocezarcarneiro/) · [Portfolio](https://github.com/juliocezarcarneiro) · [Email](mailto:juliocezarcarneiro@outlook.com)
