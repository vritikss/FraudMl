# FraudLens — System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Dashboard]
    B --> C[FastAPI REST API]
    C --> D[Input Validation]
    D --> E[StandardScaler]
    E --> F[Random Forest Model]
    F --> G[Fraud Probability]
    G --> H{Threshold 0.5}
    H -->|Above threshold| I[Fraud]
    H -->|Below threshold| J[Legitimate]
    I --> K[PostgreSQL Database]
    J --> K
    K --> L[Transaction History]
    L --> B
```

## Component Description

1. **Streamlit Dashboard:** Provides the user interface for transaction prediction and history.
2. **FastAPI:** Receives transaction data and exposes prediction and transaction-history endpoints.
3. **Input Validation:** Checks that the request contains 30 valid numerical features.
4. **StandardScaler:** Applies the same feature scaling used during model training.
5. **Random Forest:** Predicts the probability of a transaction being fraudulent.
6. **Threshold Classification:** Classifies transactions using the selected threshold of 0.5.
7. **PostgreSQL:** Stores prediction results and timestamps.
8. **Transaction History:** Retrieves stored predictions for dashboard display.

## Deployment Architecture

- Dashboard: Render Web Service using Docker.
- API: Render Web Service using Docker.
- Database: Render PostgreSQL.
- Source code and model artifacts: GitHub.