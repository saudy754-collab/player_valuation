# Football Player Market Value Prediction

Estimates a football player's market value (EUR) from profile, performance,
transfer and injury data. The final model is a tuned **XGBoost** regressor with
**R² = 0.632** on held-out test data.

## Why

Player valuations often depend on scouting opinion and negotiation leverage.
This project explores how much of a player's value can be estimated from
measurable features.

## Data

33,590 players with a positive market value, merged on `player_id` from five
sources:

| File | Contents |
|---|---|
| `player_profiles.csv` | demographics, position, foot, club, contract |
| `player_market_value.csv` | value history (the latest value is the target) |
| `player_performances.csv` | goals, assists, minutes, cards |
| `transfer_history.csv` | transfer fees |
| `player_injuries.csv` | injuries and days missed |

Source: [5.7M+ Records - Most Comprehensive Football Dataset] (https://www.kaggle.com/datasets/xfkzujqjvx97n/football-datasets) on Kaggle, listed under [CC0 1.0 (public domain)](https://creativecommons.org/publicdomain/zero/1.0/).

The data is not included in this repository.

## Method

1. **Missing values:** filled column by column (`0`, `"None"`, mode or median).
   Heights of 0 cm are treated as missing.
2. **Features:** age, years since valuation, and country and club tiers.
3. **Skew:** Box-Cox on numeric features with skew above 0.5.
4. **Encoding:** one-hot encoding, giving 75 columns.
5. **Models:** Linear Regression, Random Forest and XGBoost, tuned with
   `RandomizedSearchCV` (5-fold) on an 80/20 train/test split.

Medians, mode, lambdas and encoder categories are learned from the training
split only.

## Results

| Model | CV RMSE | Test MAE | Test RMSE | Test R² |
|---|---|---|---|---|
| **XGBoost** | **€3.66M** | **€1.30M** | **€4.48M** | **0.632** |
| Random Forest | €3.85M | €1.35M | €4.85M | 0.568 |
| Linear Regression | €4.30M | €1.72M | €5.49M | 0.447 |

The model was chosen by cross-validation RMSE.

## What changed from the original notebook

- Club names now match the dataset's spelling (for example `Arsenal FC`), so the
  club tiers actually apply. Players without a club have their own group.
- The test set now groups each club column from its own values, not from the
  current club.
- Preprocessing is written once and applied to both train and test.

XGBoost's test R² went from 0.461 in the notebook to 0.632. The effect of each
change was not measured separately.

## How to run

Put the merged dataset at `data/data.csv` (created by the data collection cells
of the notebook), then:

```bash
pip install -r requirements.txt
python src/player_valuation/train.py
```

The best model and preprocessing values are saved to `models/model.joblib`.
On macOS, XGBoost also needs `brew install libomp`.

## Project structure

| File (in `src/player_valuation/`) | Purpose |
|---|---|
| `data.py` | load the data, create age features, split X and y |
| `preprocessing.py` | `fit` and `transform` |
| `groups.py` | country and club tiers |
| `models.py` | models and search spaces |
| `train.py` | tune, evaluate and save |

## Limitations and next steps

- Market values are very skewed; predicting their logarithm is worth trying.
- Preprocessing is fitted on the whole training split before cross-validation,
  so CV scores may be slightly optimistic. A scikit-learn `Pipeline` would fix this.
- The second and third club tiers are the same for every player and add nothing.
- Career totals and current club may include information from after the
  valuation date.

## Authors

Mohamed Saudy
