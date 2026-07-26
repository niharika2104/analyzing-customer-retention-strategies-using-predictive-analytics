"""
Exploratory analysis for customer retention / churn prediction.
Run: python src/eda.py
"""

from pathlib import Path

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "Bank-Customer-Attrition-Insights-Data.csv"
OUTPUT_DIR = Path(__file__).resolve().parents[1] / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)


def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    print(f"Loaded {len(df):,} rows, {len(df.columns)} columns")
    print(f"Churn rate: {df['Exited'].mean():.1%}")
    return df


def summarize_churn_drivers(df: pd.DataFrame) -> None:
    print("\n--- Churn by Complaint Status ---")
    print(df.groupby("Complain")["Exited"].mean().rename("churn_rate"))

    print("\n--- Churn by Satisfaction Score ---")
    print(df.groupby("Satisfaction Score")["Exited"].mean().rename("churn_rate"))

    print("\n--- Churn by Number of Products ---")
    print(df.groupby("NumOfProducts")["Exited"].mean().rename("churn_rate"))


def plot_churn_by_satisfaction(df: pd.DataFrame) -> None:
    plt.figure(figsize=(8, 5))
    sns.barplot(data=df, x="Satisfaction Score", y="Exited", errorbar=None)
    plt.title("Churn Rate by Satisfaction Score")
    plt.ylabel("Churn Rate")
    plt.tight_layout()
    out = OUTPUT_DIR / "churn_by_satisfaction.png"
    plt.savefig(out, dpi=150)
    plt.close()
    print(f"\nSaved plot: {out}")


def main() -> None:
    df = load_data()
    summarize_churn_drivers(df)
    plot_churn_by_satisfaction(df)


if __name__ == "__main__":
    main()
