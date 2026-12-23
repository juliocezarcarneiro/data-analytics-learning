# Nonprofit Funding Success Predictor

Which funding applications to the Alphabet Soup foundation are likely to succeed?

## What I did

1. **Prepared** the data: dropped the ID and name columns, grouped rare application types and classifications into "Other", encoded the categories and scaled the numbers.
2. **Built** a neural network with two hidden layers (128 and 64 neurons) and tested different layer sizes, epochs and groupings.
3. **Compared** it with an XGBoost model tuned over 50 trials with Optuna.

## What I found

| Model | Accuracy |
|---|---:|
| Neural network | about 73% |
| XGBoost | 75.02% |

The neural network fell short of the 75% target. XGBoost reached it, with a ROC AUC of 0.82, and it's also easier to explain, so it's the one I'd use.

The notebooks are `AlphabetSoupCharity.ipynb` and `AlphabetSoupCharity_Optimization.ipynb`. The trained network is saved as `AlphabetSoupCharity.h5`.

## Tools

Python, TensorFlow, Keras, scikit-learn, XGBoost, Optuna

## Sources

TensorFlow, scikit-learn and pandas documentation, Google Colab.

## Contact

**Julio Carneiro** · Data Analyst · Toronto, ON
[LinkedIn](https://www.linkedin.com/in/juliocezarcarneiro/) · [Portfolio](https://github.com/juliocezarcarneiro) · [Email](mailto:juliocezarcarneiro@outlook.com)
