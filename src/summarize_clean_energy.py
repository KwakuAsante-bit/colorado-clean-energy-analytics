"""Reproducible summary script for the Colorado clean energy project."""

from pathlib import Path

import pandas as pd


DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "colorado_clean_energy_final.csv"


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    print("Rows, columns:", df.shape)
    print("Years:", df["year"].min(), "-", df["year"].max())
    print("Counties:", df["county_name"].nunique())
    print("\nStatewide core clean energy jobs by year:")
    print(df.groupby("year")["core_clean_energy_jobs"].sum())
    latest_year = df["year"].max()
    print(f"\nTop counties in {latest_year}:")
    print(
        df[df["year"] == latest_year]
        .sort_values("core_clean_energy_jobs", ascending=False)
        [["county_name", "core_clean_energy_jobs", "core_energy_job_growth"]]
        .head(10)
        .to_string(index=False)
    )


if __name__ == "__main__":
    main()
