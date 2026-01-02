"""
Build processed CSVs from hard-coded, cited reference points.

This repository intentionally keeps a small set of "anchor points" (selected years) so that
figures are easy to understand and cite in a narrative about long-run transformation.

If you want a *dense* annual time series, use the "Suggested extensions" section in docs/README.md.
"""
from __future__ import annotations

from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "processed"
OUT.mkdir(parents=True, exist_ok=True)


def main() -> None:
    # Population (selected years) — Copenhagen municipality
    population = pd.DataFrame(
        {
            "year": [1995, 2006, 2011, 2016, 2021, 2025],
            "population": [471_300, 501_158, 539_542, 591_481, 638_117, 667_099],
        }
    )
    population.to_csv(OUT / "population_copenhagen.csv", index=False)

    # Owner-occupied flats: average price per m² (nominal), Copenhagen municipality
    flats = pd.DataFrame(
        {
            "year": [1992, 2024],
            "price_dkk_per_m2": [7_195, 54_244],
        }
    )
    flats.to_csv(OUT / "flat_prices_copenhagen.csv", index=False)

    # Metro annual passengers (millions)
    metro = pd.DataFrame(
        {
            "year": [2022, 2023, 2024],
            "passengers_millions": [108, 120, 126],
        }
    )
    metro.to_csv(OUT / "metro_passengers.csv", index=False)

    # District disposable income change (2013 → 2023), Copenhagen municipality bydel
    income = pd.DataFrame(
        {
            "district": [
                "Indre By/Christianshavn",
                "Østerbro",
                "Nørrebro",
                "Vesterbro/Kongens Enghave",
                "Valby",
                "Vanløse",
                "Brønshøj-Husum",
                "Bispebjerg",
                "Amager Øst",
                "Amager Vest",
            ],
            "income_2013_tdk": [290, 261, 198, 228, 237, 253, 235, 200, 228, 244],
            "income_2023_tdk": [362, 316, 242, 288, 272, 291, 270, 236, 276, 285],
            "pct_change_2013_2023": [24.9, 21.1, 22.3, 26.4, 15.2, 14.8, 14.9, 17.5, 20.9, 16.6],
        }
    )
    income.to_csv(OUT / "income_change_by_district_2013_2023.csv", index=False)


if __name__ == "__main__":
    main()
