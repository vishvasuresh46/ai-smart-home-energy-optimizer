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


## Screenshots

### Input
<img width="1333" height="588" alt="Screenshot 2026-12-26 232137" src="https://github.com/user-attachments/assets/e6c50271-19f4-410e-b8eb-5585239b26f6" />
<img width="1315" height="563" alt="Screenshot 2026-12-26 232221" src="https://github.com/user-attachments/assets/77c05250-ea07-4752-b850-fb7617dd35f2" />
### Result
<img width="1293" height="435" alt="Screenshot 2026-12-26 232230" src="https://github.com/user-attachments/assets/1cbd0ea1-6ab0-4a8c-bf82-17dbbb7b2006" />
### Graphs
<img width="1252" height="498" alt="Screenshot 2026-12-26 232240" src="https://github.com/user-attachments/assets/f66a58a0-dd4f-470c-a3be-d2a748e904f4" />

