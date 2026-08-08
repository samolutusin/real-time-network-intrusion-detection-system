import pandas as pd

from config import RAW_DATA, PROCESSED_DATA, ALL_FEATURES, TARGET

def preprocess():
    df = pd.read_csv(RAW_DATA)

    required = ALL_FEATURES + [TARGET]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df = df[required].drop_duplicates().dropna()
    df["protocol"] = df["protocol"].astype(str).str.upper()
    df["label"] = df["label"].astype(str).str.upper()

    valid_labels = {"BENIGN", "ATTACK"}
    df = df[df["label"].isin(valid_labels)]

    PROCESSED_DATA.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_DATA, index=False)

    print(f"Saved {len(df):,} processed rows to {PROCESSED_DATA}")
    print(df["label"].value_counts())

if __name__ == "__main__":
    preprocess()
