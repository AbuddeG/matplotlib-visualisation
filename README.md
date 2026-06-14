# Modern Global Development Visualization

A Python project that visualizes global development metrics using real-world data from the World Bank API. This project demonstrates best practices in data visualization, data processing, and API integration.

## 📊 Overview

This project fetches economic and health indicators from the World Bank and creates three publication-ready visualizations that reveal the relationship between wealth, health, and development across world regions.

## 🎯 Visualizations

### 1. Bar Plot: Average Life Expectancy by Region
Shows the average life expectancy across seven major world regions in the latest available year. Regions are color-coded and sorted from highest to lowest life expectancy.

**Output:** `bar_plot_life_expectancy_by_region.png`

### 2. Line Plot: Life Expectancy Trends (2000–Present)
Tracks how life expectancy has evolved over the past two decades for five representative countries:
- United States
- China
- Germany
- Nigeria
- Kenya

This visualization highlights regional development disparities and the trajectory of health improvements.

**Output:** `line_plot_life_expectancy_trends_modern.png`

### 3. Scatter Plot: GDP per Capita vs Life Expectancy
Illustrates the correlation between economic development (GDP per capita) and longevity outcomes. Each point represents a country, colored by region, with bubble size proportional to population. Uses a logarithmic scale for GDP to handle the wide range of values.

**Output:** `scatter_plot_gdp_vs_life_expectancy_modern.png`

## 🛠️ Prerequisites

- Python 3.6+
- Required packages:
  - `pandas` — Data manipulation and analysis
  - `matplotlib` — Data visualization
  - `requests` — HTTP library for API calls

## 📦 Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/AbuddeG/matplotlib-visualisation.git
   cd matplotlib-visualisation
