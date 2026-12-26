# AI Smart Home Energy Optimizer

A Flask web app that predicts household energy consumption and electricity bill using Linear Regression.

## Model Results (20% test data)
| Model | R² | MAE |
|---|---|---|
| Energy consumption | 0.957 | 0.252 |
| Bill amount | 0.987 | 24.4 |

Inputs used by the model: temperature, occupants, appliance usage hours.
Appliance counts are used only for the graph. Tips are rule-based.

## Tech Stack
Python, pandas, scikit-learn, Flask, SQLite, HTML, CSS, JavaScript, Chart.js

## How to Run
1. `pip install flask flask-cors pandas scikit-learn openpyxl joblib`
2. `cd backend`
3. `python train_models.py`
4. `python app.py`
5. Open `frontend/index.html`