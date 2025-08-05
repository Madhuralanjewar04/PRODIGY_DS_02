#  Titanic Data Visualization with Seaborn

This project explores the classic **Titanic dataset** using **Seaborn** and **Matplotlib** to visualize key insights such as survival rates, gender distribution, and age patterns.

---

## Overview

Using Seaborn’s built-in Titanic dataset, this script creates four visualizations:

1. **Survival Count** – How many passengers survived vs did not.
2. **Gender Distribution** – Count of male and female passengers.
3. **Gender-wise Survival** – Survival rates based on gender.
4. **Age Distribution** – Age distribution of passengers with a histogram and KDE curve.

Each chart is color-coded using an **orange-themed palette** (`#FFA500`, `#FF8C00`) and styled with Seaborn’s `"whitegrid"` for clarity.


##  Dataset

- No external CSV is needed.
- Data is loaded directly from Seaborn using:
  ```python
  sns.load_dataset('titanic')
