# Concrete Compressive Strength Predictor

A machine learning web app that predicts the compressive strength (in MPa) of concrete from its mix composition and age.

## Dataset
UCI Concrete Compressive Strength dataset: 1,030 concrete mixes with 8 inputs and 1 target.

| Input | Meaning |
|---|---|
| cement, slag, fly_ash, water, superplasticizer | kg per m3 of mixture |
| coarse_agg, fine_agg | kg per m3 of mixture |
| age | days (1 to 365) |
| **strength** (target) | compressive strength in MPa |

## Data cleaning
- Renamed long column names (with units) to short, code-friendly names
- Checked for missing values: none found
- Found and removed 25 duplicate rows (1,030 -> 1,005 rows)
- Zeros in `slag`, `fly_ash` and `superplasticizer` were kept on purpose: they mean the ingredient was not used in that mix, not missing data
- Checked `describe()` for impossible values: none found

## Models compared
Train/test split 80/20, `random_state=42`, scored with R2 on the test set.

| Model | R2 |
|---|---|
| Linear Regression | 0.58 |
| Gradient Boosting | 0.89 |
| Random Forest | 0.91 |
| **XGBoost (final model)** | **0.94** |



Linear Regression performs poorly because the relationship between mix ingredients and strength is not a straight line (for example, strength grows quickly with age at first, then flattens). Tree-based models capture this non-linear behaviour.

## Validation
| Method | R2 (XGBoost) |
|---|---|
| Random 80/20 split | 0.94 |
| 5-fold CV (shuffled) | 0.93 |
| 5-fold CV grouped by mix recipe | 0.88 |

The same mix recipe appears in the dataset at several ages, so a random split can place the same recipe in both train and test and give an optimistic score. Grouping by recipe tests the model on unseen mixes, so 0.88 is the more realistic estimate.

## Web app
A Flask app takes the 8 inputs and returns the predicted strength.

Example: cement 540, slag 0, fly_ash 0, water 162, superplasticizer 2.5, coarse_agg 1040, fine_agg 676, age 28 -> about 79.7 MPa (actual value in the dataset: about 80 MPa).

## Run locally
```
pip3 install flask pandas scikit-learn xgboost
python3 app.py
```
Then open http://127.0.0.1:5001

Note: the model was saved with an older XGBoost version, so a version warning may appear when the app starts. It does not stop the app from working.

## Project structure
```
app.py                 Flask app
templates/index.html   input form
concrete_model.pkl     trained XGBoost model and column names
Concrete_Data.xls      dataset
```

## Tech stack
Python, pandas, scikit-learn, XGBoost, Flask, HTML/CSS