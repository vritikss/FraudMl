import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from imblearn.over_sampling import SMOTE


def prepare_data(data_path):
    df = pd.read_csv(data_path)

    df_clean = df.drop_duplicates().copy()

    X = df_clean.drop("Class", axis=1)
    y = df_clean["Class"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    scaler = StandardScaler()

    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    smote = SMOTE(random_state=42)

    X_train_resampled, y_train_resampled = smote.fit_resample(
        X_train_scaled,
        y_train
    )

    return (
    X_train_scaled,
    X_test_scaled,
    y_train,
    y_test,
    X_train_resampled,
    y_train_resampled,
    scaler
    )