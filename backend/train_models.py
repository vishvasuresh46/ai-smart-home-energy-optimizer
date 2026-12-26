from pathlib import Path
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parent.parent
FEATURES = ["temperature", "num_occupants", "appliance_usage_hours"]

df = pd.read_excel(ROOT / "dataset" / "dataset.xlsx").dropna()
train, test = train_test_split(df, test_size=0.2, random_state=42)

# bill_amount is NOT an input for energy: the bill is unknown before usage
jobs = [
    ("energy (linear)", LinearRegression(), FEATURES, "energy_consumption", "energy_model.pkl"),
    ("energy (random forest)", RandomForestRegressor(random_state=42), FEATURES, "energy_consumption", None),
    ("bill", LinearRegression(), ["energy_consumption"], "bill_amount", "bill_model.pkl"),
]
(ROOT / "backend" / "models").mkdir(exist_ok=True)
for name, model, cols, target, filename in jobs:
    model.fit(train[cols], train[target])
    pred = model.predict(test[cols])
    print(f"{name}: R2={r2_score(test[target], pred):.3f} MAE={mean_absolute_error(test[target], pred):.3f}")
    if filename:
        joblib.dump(model, ROOT / "backend" / "models" / filename)
