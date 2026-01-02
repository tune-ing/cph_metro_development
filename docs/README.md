
# Copenhagen Metro & Urban Transformation (≈1992–2025)

This folder is a compact, reproducible mini‑dataset (and figure pack) you can use in a narrative about how Copenhagen has transformed over the last ~30 years—focusing on:

- **Metro expansion and ridership growth**
- **Citywide and district‑level socioeconomic change (gentrification‑linked proxies)**

The repository is intentionally small (selected “anchor years” rather than full time series) to make the story easy to follow and cite.

## Quick start

```bash
# from the project root
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/make_figures.py
```

Outputs are written to `./figures/`.

## Folder structure

```
copenhagen_metro_gentrification/
├── data/
│   ├── processed/
│   │   ├── population_copenhagen.csv
│   │   ├── flat_prices_copenhagen.csv
│   │   ├── metro_passengers.csv
│   │   └── income_change_by_district_2013_2023.csv
│   └── raw/
│       └── (optional place for raw source files if you download them)
├── figures/
│   ├── cph_population.png
│   ├── cph_flat_price.png
│   ├── cph_metro_passengers.png
│   └── cph_income_change_choropleth.png
├── scripts/
│   ├── build_processed_data.py
│   └── make_figures.py
└── docs/
    └── README.md   (this file)
```

## Data files (what each represents)

### 1) Population (Copenhagen municipality)
- **File:** `data/processed/population_copenhagen.csv`
- **Metric:** Total population in **Københavns Kommune** (selected benchmark years)

**Primary reference used for values**
- Københavns Kommune (2025). *Status på København 2025 – Nøgletal for København* (PDF).  
  https://www.kk.dk/sites/default/files/2025-08/Status%20p%C3%A5%20K%C3%B8benhavn%202025%20UA.pdf

### 2) Owner‑occupied flat prices (Copenhagen municipality)
- **File:** `data/processed/flat_prices_copenhagen.csv`
- **Metric:** Average sale price per m² (nominal DKK) for owner‑occupied flats (selected benchmark years)

**Reference used for the two anchor points**
- Estate (2024‑09‑09). “Københavnske ejerlejligheder er blevet 6,5 gange dyrere på 30 år” (analysis based on Finans Danmark and Boligsiden figures).  
  https://www.estate.dk/nyheder/kobenhavnske-ejerlejligheder-er-blevet-65-gange-dyrere-pa-30-ar-14026756

> Note: This is a *two‑point* “anchor” series (1992 vs 2024). If you need a full annual series, use Statistics Denmark / Finans Danmark time series and rebuild `flat_prices_copenhagen.csv`.

### 3) Metro passenger journeys (Copenhagen Metro systemwide)
- **File:** `data/processed/metro_passengers.csv`
- **Metric:** Annual passenger journeys (millions)

**Primary reference used for values**
- Metroselskabet (posted 14 Jan 2025). “Record year for the Metro: Six million more passengers in 2024.”  
  https://metroselskabet.dk/en/contact-and-press/press/press-releases/record-year-for-the-metro-six-million-more-passengers-in-2024/

### 4) District‑level income change (gentrification proxy)
- **File:** `data/processed/income_change_by_district_2013_2023.csv`
- **Metric:** Percentage change in **average disposable income per resident** by Copenhagen district (bydel), 2013→2023.

**Primary reference used for values**
- Københavns Kommune (2025). *Status på København 2025 – Indkomst* (table “Gns. disponibel indkomst i 2013/2023” and “Stigning … 2013‑2023”).  
  Same PDF as above: https://www.kk.dk/sites/default/files/2025-08/Status%20p%C3%A5%20K%C3%B8benhavn%202025%20UA.pdf

### Choropleth note (important)
The figure `figures/cph_income_change_choropleth.png` is a **schematic (non‑geographic) choropleth**: it’s a tile layout that preserves the district names and values but does not draw true district boundaries.

If you need a true geographic choropleth, you can join the income table to district boundary polygons (e.g., the City of Copenhagen “Neighborhoods/bydele” dataset on Open Data DK) and plot via GeoPandas:

- Dataset landing page: https://www.opendata.dk/city-of-copenhagen/bydele  
- WFS endpoint used by the dataset: https://wfs-kbhkort.kk.dk/k101/ows?SRSNAME=EPSG%3A4326&outputFormat=json&request=GetFeature&service=WFS&typeName=k101%3Abydel&version=1.0.0

## Metro expansion context (narrative anchors)

A typical narrative scaffold (you can adapt):

- 2002–2007: Metro M1/M2 opened; airport extension followed.
- 2019: Cityringen (M3) opened and reshaped cross‑city accessibility.
- 2024: M4 extension to Sydhavn/Valby opened; ridership hit a new record.
- Concurrently: population growth + rising housing prices + uneven district‑level income growth.

## How to reproduce exactly
- **Processed data:** `python scripts/build_processed_data.py`
- **Figures:** `python scripts/make_figures.py`

## Suggested extensions (if you want to go deeper)
- Station‑buffer (e.g., 800m) analysis around new M4 stations
- Full time series (annual) for prices and population
- District‑level housing prices, educational attainment, tenure mix, or rent burden
- Difference‑in‑differences comparing metro vs non‑metro neighborhoods
