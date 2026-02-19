# User Data Insights & Analytics

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/Library-Pandas-blueviolet.svg" alt="Pandas">
  <img src="https://img.shields.io/badge/Library-Seaborn-orange.svg" alt="Seaborn">
</p>

A comprehensive data analysis pipeline that extracts, cleans, and visualizes user demographics from the **DummyJSON API**. This tool provides deep insights into user distributions, geographic trends, and physical correlations.

---

## Data Insights Summary

Based on the latest run of 100 users:

*   **Gender Balance**: 52% Female / 48% Male.
*   **Age Profile**: Average age is **31.7 years** (ranging from 23 to 46).
*   **Geographic Hub**: **Phoenix** is the top city with the most users (9).
*   **Physical Metrics**: Average Height: **176.4 cm** | Average Weight: **75.0 kg**.
*   **Correlations**: Found no significant relationship between age and physical metrics (Weak negative correlation).

---

## Visualizations

### 1. Gender Distribution
<p align="center">
  <img src="plots/1_users_by_gender.png" alt="Gender Count"><br>
  <i>Distribution of users across genders.</i>
</p>

### 2. Age Distribution by Gender
<p align="center">
  <img src="plots/2_age_distribution_by_gender.png" alt="Age Boxplot"><br>
  <i>Boxplot showing the age range and median for each gender.</i>
</p>

### 3. Top 10 Cities with Most Users
<p align="center">
  <img src="plots/3_top_10_cities.png" alt="Top Cities"><br>
  <i>Ranking of cities by user concentration.</i>
</p>

### 4. Age vs Height Correlation
<p align="center">
  <img src="plots/4_age_vs_height.png" alt="Age vs Height"><br>
  <i>Scatter plot exploring if height varies with age.</i>
</p>

### 5. Age vs Weight Correlation
<p align="center">
  <img src="plots/5_age_vs_weight.png" alt="Age vs Weight"><br>
  <i>Scatter plot exploring if weight varies with age.</i>
</p>

### 6. Height vs Weight Density Map
<p align="center">
  <img src="plots/6_height_vs_weight_joint.png" alt="Height vs Weight Density"><br>
  <i>Joint density plot showing the distribution overlap between height, weight, and gender.</i>
</p>

---

## Technical Workflow

1.  **Ingestion**: Fetches JSON data via `requests` from `dummyjson.com/users`.
2.  **Transformation**: 
    *   Unnests `address` objects to extract `city` and `country`.
    *   Fills missing values using mean imputation for `age`, `height`, and `weight`.
3.  **Analysis**: Calculates descriptive statistics and Pearson correlations using `pandas`.
4.  **Visualization**: Generates 6 distinct plots using `seaborn` and `matplotlib`.

---

## Getting Started

### Prerequisites
```bash
pip install pandas requests seaborn matplotlib
```

### Installation & Usage
1. Clone this repository.
2. Navigate to the project folder.
3. Run the analysis:
```bash
python Project_Analysis.py
```

### Output
*   **Terminal**: Prints a detailed statistical report.
*   **GUI**: Opens interactive windows for each plot.
*   **Export**: Saves high-resolution PNGs to the `/plots` directory.

---

## Project Structure
```text
├── Project_Analysis.py    # Main Analysis Script
├── README.md              # Project Documentation
└── plots/                 # Exported Visualizations
```
