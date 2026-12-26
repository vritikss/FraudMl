# FraudLens — Credit Card Fraud Detection System

FraudLens is an end-to-end machine learning application that detects potentially fraudulent credit card transactions using a Random Forest classifier. It provides real-time predictions through a FastAPI backend and an interactive Streamlit dashboard.

## Live Demo

- **Dashboard:** https://fraudlens-dashboard-70qg.onrender.com
- **API:** https://fraudlens-apii.onrender.com
- **API Documentation:** https://fraudlens-apii.onrender.com/docs

## Features

- Exploratory Data Analysis (EDA)
- Data preprocessing and feature scaling
- Handling class imbalance using SMOTE during model experimentation
- Random Forest model training and hyperparameter tuning
- Fraud probability prediction
- Threshold-based classification
- Model explainability using SHAP
- REST API using FastAPI
- Interactive Streamlit dashboard
- PostgreSQL transaction storage
- Docker containerization
- Automated API testing
- Experiment tracking using Weights & Biases

## Tech Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Machine Learning | Scikit-learn, Imbalanced-learn |
| Explainability | SHAP |
| API | FastAPI, Uvicorn |
| Dashboard | Streamlit, Plotly |
| Database | PostgreSQL, SQLAlchemy |
| Deployment | Render |
| Containerization | Docker |
| Experiment Tracking | Weights & Biases |
| Testing | Pytest |

## Dataset

The project uses the Credit Card Fraud Detection dataset containing 284,807 transactions and 30 input features.

The target variable is `Class`:
- `0` — Legitimate transaction
- `1` — Fraudulent transaction

The dataset is highly imbalanced, making precision, recall and F1-score important evaluation metrics.

## Model Performance

The tuned Random Forest model achieved the following validation results:

| Metric | Score |
|---|---:|
| Precision | 0.96 |
| Recall | 0.84 |
| F1-score | 0.90 |

The classification threshold selected during validation was 0.5.

## Project Structure

```text
FraudMl/
├── api/
│   ├── main.py
│   ├── database.py
│   └── models.py
├── dashboard/
│   └── app.py
├── data/
├── models/
│   ├── fraud_model.pkl
│   ├── scaler.pkl
│   └── threshold.pkl
├── notebooks/
├── src/
│   └── preprocessing.py
├── tests/
├── Dockerfile.api
├── Dockerfile.dashboard
├── docker-compose.yml
├── requirements.txt
├── requirements-docker.txt
└── README.md
```

## Running Locally

1. Clone the repository:

```bash
git clone https://github.com/vritikss/FraudMl.git
cd FraudMl
```

2. Create and activate a virtual environment.

3. Install dependencies:

```bash
pip install -r requirements-docker.txt
```

4. Configure your PostgreSQL connection using environment variables.

5. Start the API:

```bash
uvicorn api.main:app --reload
```

6. Start the dashboard in another terminal:

```bash
streamlit run dashboard/app.py
```

Set `API_URL` to the API address when running the dashboard.

## Future Improvements

- Add authentication and role-based access.
- Improve prediction monitoring and model drift detection.
- Introduce real-time transaction data ingestion.
- Add richer model explainability to the dashboard.
- Implement automated model retraining.

## Author

Developed as an end-to-end machine learning project.