"""
Generate figures for the Copenhagen Metro & urban transformation mini-dataset.

This script reproduces the PNG figures in ./figures from the processed CSVs in ./data/processed.

Usage
-----
python scripts/make_figures.py

Outputs
-------
- figures/cph_population.png
- figures/cph_flat_price.png
- figures/cph_metro_passengers.png
- figures/cph_income_change_choropleth.png   (schematic choropleth)
"""
from __future__ import annotations

from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
FIGS = ROOT / "figures"


def plot_series(df: pd.DataFrame, x: str, y: str, title: str, ylabel: str, outpath: Path) -> None:
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(df[x], df[y], marker="o")
    ax.set_title(title)
    ax.set_xlabel("Year")
    ax.set_ylabel(ylabel)
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(outpath, dpi=200)
    plt.close(fig)


def schematic_choropleth_income(df: pd.DataFrame, outpath: Path) -> None:
    """
    Create a schematic choropleth (tile map) for district income change.

    Rationale
    ---------
    A true geographic choropleth requires district boundary polygons (GeoJSON/shapefile).
    Because this archive is meant to be portable/offline, we ship a schematic (non-geographic)
    tile layout that still communicates *which* districts changed the most.

    The values come from "Status på København 2025" (Københavns Kommune) and represent
    percentage growth in average disposable income (2013→2023) by district (bydel).
    """
    layout = {
        "Brønshøj-Husum": (0, 0),
        "Bispebjerg": (1, 0),
        "Østerbro": (2, 0),
        "Vanløse": (0, 1),
        "Nørrebro": (1, 1),
        "Indre By/Christianshavn": (2, 1),
        "Valby": (0, 2),
        "Vesterbro/Kongens Enghave": (1, 2),
        "Amager Vest": (2, 2),
        "Amager Øst": (3, 2),
    }

    values = df.set_index("district")["pct_change_2013_2023"].to_dict()
    vmin, vmax = float(np.min(list(values.values()))), float(np.max(list(values.values())))

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.set_aspect("equal")

    for dist, (c, r) in layout.items():
        val = values.get(dist, np.nan)
        if np.isnan(val):
            face = (0.9, 0.9, 0.9, 1.0)
            label = dist
        else:
            face = plt.cm.Blues((val - vmin) / (vmax - vmin) if vmax > vmin else 0.5)
            label = f"{dist}\n{val:.1f}%"

        rect = patches.Rectangle((c, -r), 1, 1, linewidth=1, edgecolor="black", facecolor=face)
        ax.add_patch(rect)
        ax.text(c + 0.5, -r + 0.5, label, ha="center", va="center", fontsize=9, wrap=True)

    ax.set_xlim(-0.2, 4.2)
    ax.set_ylim(-3.2, 0.2)
    ax.axis("off")

    sm = plt.cm.ScalarMappable(cmap="Blues", norm=plt.Normalize(vmin=vmin, vmax=vmax))
    cbar = fig.colorbar(sm, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("Disposable income growth (%, 2013→2023)")
    ax.set_title("Copenhagen districts: disposable income growth (schematic choropleth)")

    fig.tight_layout()
    fig.savefig(outpath, dpi=200)
    plt.close(fig)


def main() -> None:
    FIGS.mkdir(parents=True, exist_ok=True)

    pop = pd.read_csv(DATA / "population_copenhagen.csv")
    flat = pd.read_csv(DATA / "flat_prices_copenhagen.csv")
    metro = pd.read_csv(DATA / "metro_passengers.csv")
    income = pd.read_csv(DATA / "income_change_by_district_2013_2023.csv")

    plot_series(
        pop, "year", "population",
        "Copenhagen municipality population (selected years)",
        "Population",
        FIGS / "cph_population.png"
    )
    plot_series(
        flat, "year", "price_dkk_per_m2",
        "Average owner-occupied flat price (Copenhagen municipality, selected years)",
        "DKK per m² (nominal)",
        FIGS / "cph_flat_price.png"
    )
    plot_series(
        metro, "year", "passengers_millions",
        "Copenhagen Metro annual passengers (selected years)",
        "Passenger journeys (millions)",
        FIGS / "cph_metro_passengers.png"
    )

    schematic_choropleth_income(income, FIGS / "cph_income_change_choropleth.png")


if __name__ == "__main__":
    main()
