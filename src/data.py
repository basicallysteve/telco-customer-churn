import pandas as pd
from sklearn.model_selection import train_test_split, StratifiedKFold
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer


def load_and_clean(path="WA_Fn-UseC_-Telco-Customer-Churn.csv"):
    df = pd.read_csv(path)

    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df = df.dropna(subset=["TotalCharges"])
    df = df.drop("customerID", axis=1)
    df["Churn"] = df["Churn"].map({"No": 0, "Yes": 1})

    return df


def split(df, test_size=0.2, random_state=42):
    X = df.drop("Churn", axis=1)
    y = df["Churn"]
    return train_test_split(X, y, test_size=test_size, stratify=y, random_state=random_state)


def make_preprocessor(X_train):
    categorical_cols = X_train.select_dtypes(include=["object", "string"]).columns
    numerical_cols = X_train.select_dtypes(include=["number"]).columns

    return ColumnTransformer(transformers=[
        ("categorical", OneHotEncoder(handle_unknown="ignore"), categorical_cols),
        ("numerical", "passthrough", numerical_cols),
    ])


def make_cv(n_splits=5, random_state=42):
    return StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=random_state)
