"""Monthly asking rent in KZT. Run this file for both evaluation protocols."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import GroupKFold, cross_val_predict, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

DATA = Path(__file__).resolve().parent / "data" / "rent.csv"
NUM = ["area_m2", "rooms", "floor", "total_floors", "Distance_to_MUIT_km"]
CAT = ["district", "condition", "furnishing"]
FEATURES = NUM + CAT
TARGET = "monthly_rent_kzt"
SEED = 42


def load_data():
    return pd.read_csv(DATA)


def split_rows(frame):
    train, holdout = train_test_split(np.arange(len(frame)), test_size=.30, random_state=SEED)
    valid, test = train_test_split(holdout, test_size=.50, random_state=SEED)
    return train, valid, test


def pipeline():
    transform = ColumnTransformer([
        ("numeric", StandardScaler(), NUM),
        ("categorical", OneHotEncoder(handle_unknown="ignore", sparse_output=False), CAT),
    ], sparse_threshold=0.0)
    return make_pipeline(transform, RandomForestRegressor(
        n_estimators=100, max_depth=5, random_state=SEED, n_jobs=1
    ))


def train_model(frame):
    train, _, _ = split_rows(frame)
    return pipeline().fit(frame.iloc[train][FEATURES], frame.iloc[train][TARGET])


def estimate(model, frame, row):
    for field in CAT:
        if row.get(field) not in set(frame[field]):
            raise ValueError(f"Unknown {field}.")
    for field in NUM:
        value = float(row[field])
        if not np.isfinite(value) or not frame[field].min() <= value <= frame[field].max():
            raise ValueError(f"{field} is outside the observed range.")
        if field in ("rooms", "floor", "total_floors") and not value.is_integer():
            raise ValueError(f"{field} must be a whole number.")
    if row["floor"] > row["total_floors"]:
        raise ValueError("The apartment floor exceeds the building height.")
    return round(float(model.predict(pd.DataFrame([row], columns=FEATURES))[0]))


def grouped_mae(frame):
    pred = cross_val_predict(pipeline(), frame[FEATURES], frame[TARGET],
                             groups=frame["complex_group"], cv=GroupKFold(n_splits=5))
    return mean_absolute_error(frame[TARGET], pred)


if __name__ == "__main__":
    df = load_data()
    rf = train_model(df)
    for label, idx in zip(["Validation", "Test"], split_rows(df)[1:]):
        pred = rf.predict(df.iloc[idx][FEATURES])
        print(f"{label} MAE: {mean_absolute_error(df.iloc[idx][TARGET], pred):,.0f} KZT")
    print(f"Unseen complexes, pooled five-fold MAE: {grouped_mae(df):,.0f} KZT")
