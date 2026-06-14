#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Modern Global Development Visualization Project
(Data Source: World Bank API)

Visualizations:
1. Bar Plot:
   Average Life Expectancy by Region (Latest Available Year)

2. Line Plot:
   Life Expectancy Trends (2000–Latest)

3. Scatter Plot:
   GDP per Capita vs Life Expectancy (Latest)

Outputs:
- bar_plot_life_expectancy_by_region.png
- line_plot_life_expectancy_trends_modern.png
- scatter_plot_gdp_vs_life_expectancy_modern.png
"""

import pandas as pd
import matplotlib.pyplot as plt
import requests
from matplotlib.patches import Patch

# ============================================================
# CONFIGURATION
# ============================================================

START_YEAR = 2000

plt.style.use("ggplot")

plt.rcParams.update({
    "figure.figsize": (12, 8),
    "font.size": 13,
    "axes.titlesize": 18,
    "axes.labelsize": 14,
    "savefig.dpi": 300,
    "savefig.bbox": "tight"
})

REGION_COLORS = {
    "Sub-Saharan Africa": "#E69F00",
    "Europe & Central Asia": "#0072B2",
    "East Asia & Pacific": "#009E73",
    "South Asia": "#56B4E9",
    "North America": "#D55E00",
    "Latin America & Caribbean": "#CC79A7",
    "Middle East & North Africa": "#999999"
}

BASE = "https://api.worldbank.org/v2"

# ============================================================
# FUNCTIONS
# ============================================================


def get_indicator(indicator):

    url = (
        f"{BASE}/country/all/indicator/"
        f"{indicator}"
        f"?format=json&per_page=25000"
    )

    print(f"Loading {indicator}...")

    r = requests.get(url, timeout=60)
    r.raise_for_status()

    data = r.json()

    rows = []

    for item in data[1]:

        if (
            item["value"] is not None
            and item["countryiso3code"]
        ):

            rows.append({
                "country": item["country"]["value"],
                "country_code": item["countryiso3code"],
                "year": int(item["date"]),
                "value": item["value"]
            })

    return pd.DataFrame(rows)


# ============================================================
# DOWNLOAD DATA
# ============================================================

print("\nDownloading World Bank indicators...")

life = get_indicator("SP.DYN.LE00.IN")
gdp = get_indicator("NY.GDP.PCAP.CD")
pop = get_indicator("SP.POP.TOTL")

print("\nDownloading country metadata...")

meta_url = (
    f"{BASE}/country"
    f"?format=json"
    f"&per_page=500"
)

meta = requests.get(
    meta_url,
    timeout=60
)

meta.raise_for_status()

meta = meta.json()[1]

regions = pd.DataFrame([
    {
        "country_code": c["id"],
        "region": c["region"]["value"]
    }
    for c in meta
])

regions = regions[
    regions["region"] != "Aggregates"
]

# Merge regions

life = life.merge(
    regions,
    on="country_code",
    how="left"
)

gdp = gdp.merge(
    regions,
    on="country_code",
    how="left"
)

pop = pop.merge(
    regions,
    on="country_code",
    how="left"
)

# Rename columns

life.rename(
    columns={
        "value": "life_expectancy"
    },
    inplace=True
)

gdp.rename(
    columns={
        "value": "gdp_per_capita"
    },
    inplace=True
)

pop.rename(
    columns={
        "value": "population"
    },
    inplace=True
)

# ============================================================
# BUILD MASTER DATASET
# ============================================================

print("\nPreparing dataset...")

df = (
    life[
        [
            "country",
            "country_code",
            "year",
            "life_expectancy",
            "region"
        ]
    ]
    .merge(
        gdp[
            [
                "country_code",
                "year",
                "gdp_per_capita"
            ]
        ],
        on=[
            "country_code",
            "year"
        ]
    )
    .merge(
        pop[
            [
                "country_code",
                "year",
                "population"
            ]
        ],
        on=[
            "country_code",
            "year"
        ]
    )
)

df = df[
    df["year"] >= START_YEAR
]

df = df.dropna()

latest_year = df["year"].max()

latest = (
    df[
        df["year"] == latest_year
    ]
    .copy()
)

print(f"Latest year: {latest_year}")
print(f"Countries loaded: {len(latest)}")

# ============================================================
# BAR PLOT
# ============================================================

print("\nCreating Visualization 1...")

bar = (
    latest
    .groupby("region")
    ["life_expectancy"]
    .mean()
    .sort_values(
        ascending=False
    )
)

fig, ax = plt.subplots(
    figsize=(11, 7)
)

bars = ax.bar(
    bar.index,
    bar.values,
    color=[
        REGION_COLORS.get(
            r,
            "#777777"
        )
        for r in bar.index
    ],
    edgecolor="black"
)

for b in bars:

    ax.text(
        b.get_x()
        + b.get_width()/2,
        b.get_height()+0.3,
        f"{b.get_height():.1f}",
        ha="center"
    )

ax.set_title(
    f"Average Life Expectancy by Region ({latest_year})"
)

ax.set_ylabel(
    "Years"
)

plt.xticks(
    rotation=35
)

plt.savefig(
    "bar_plot_life_expectancy_by_region.png"
)

plt.close()

print("✓ Bar plot saved")

# ============================================================
# LINE PLOT
# ============================================================

print("\nCreating Visualization 2...")

countries = [
    "United States",
    "China",
    "Germany",
    "Nigeria",
    "Kenya"
]

fig, ax = plt.subplots(
    figsize=(12, 7)
)

for country in countries:

    subset = (
        df[
            df["country"]
            == country
        ]
        .sort_values(
            "year"
        )
    )

    if len(subset):

        ax.plot(
            subset["year"],
            subset["life_expectancy"],
            marker="o",
            linewidth=2,
            label=country
        )

ax.set_title(
    "Life Expectancy Trends (2000–Latest)"
)

ax.set_xlabel(
    "Year"
)

ax.set_ylabel(
    "Life Expectancy"
)

ax.legend()

ax.grid(
    True,
    alpha=0.3
)

plt.savefig(
    "line_plot_life_expectancy_trends_modern.png"
)

plt.close()

print("✓ Line plot saved")

# ============================================================
# SCATTER PLOT
# ============================================================

print("\nCreating Visualization 3...")

fig, ax = plt.subplots(
    figsize=(12, 8)
)

regions_list = (
    latest["region"]
    .dropna()
    .unique()
)

for region in regions_list:

    temp = (
        latest[
            latest["region"]
            == region
        ]
    )

    ax.scatter(
        temp[
            "gdp_per_capita"
        ],
        temp[
            "life_expectancy"
        ],
        s=(
            temp[
                "population"
            ]
            / 10000000
        ),
        alpha=0.7,
        label=region
    )

ax.set_xscale(
    "log"
)

ax.set_title(
    f"GDP per Capita vs Life Expectancy ({latest_year})"
)

ax.set_xlabel(
    "GDP per Capita (USD, log)"
)

ax.set_ylabel(
    "Life Expectancy"
)

ax.grid(
    True,
    alpha=0.3
)

ax.legend(
    fontsize=8
)

plt.savefig(
    "scatter_plot_gdp_vs_life_expectancy_modern.png"
)

plt.close()

print("✓ Scatter plot saved")

# ============================================================
# SUMMARY
# ============================================================

print("\n" + "=" * 60)

print("SUCCESS")

print("=" * 60)

print("\nGenerated files:")

files = [
    "bar_plot_life_expectancy_by_region.png",
    "line_plot_life_expectancy_trends_modern.png",
    "scatter_plot_gdp_vs_life_expectancy_modern.png"
]

for f in files:
    print(f"✓ {f}")

print("\nKey Findings:")

print(
    "• Life expectancy continues improving globally."
)

print(
    "• Wealth and longevity remain strongly correlated."
)

print(
    "• Growth in health outcomes slows at high income levels."
)

print(
    "• Regional inequality remains visible."
)
