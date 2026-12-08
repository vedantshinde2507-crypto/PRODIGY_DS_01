"""
Prodigy InfoTech - Data Science Internship
Task 01: Bar chart to visualize the distribution of a categorical variable
         (total population by world region).

Dataset : World_population_file.xls (World Bank - World Development Indicators)
Install : pip install pandas matplotlib seaborn xlrd
Run     : python task1.py
Output  : task1_bar_chart.png
"""

import sys

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import pandas as pd
import seaborn as sns

FILE_PATH = sys.argv[1] if len(sys.argv) > 1 else "World_population_file.xls"
YEAR = "2025"

# 1. Load data (first 3 rows of the "Data" sheet are source info -> header=3)
data = pd.read_excel(FILE_PATH, sheet_name="Data", header=3)
meta = pd.read_excel(FILE_PATH, sheet_name="Metadata - Countries")
data.columns = data.columns.astype(str)

# 2. Keep real countries only (aggregates like "World" have no Region)
df = data.merge(meta[["Country Code", "Region"]], on="Country Code", how="left")
df = df[df["Region"].notna()].dropna(subset=[YEAR])

# 3. Total population per region
region_pop = df.groupby("Region")[YEAR].sum().sort_values(ascending=False)
share = region_pop / region_pop.sum() * 100
print(region_pop.apply(lambda v: f"{v:,.0f}"))

# 4. Bar chart
sns.set_theme(style="whitegrid")
fig, ax = plt.subplots(figsize=(11, 6))
sns.barplot(x=region_pop.values, y=region_pop.index,
            hue=region_pop.index, palette="viridis", legend=False, ax=ax)

for i, (v, s) in enumerate(zip(region_pop.values, share.values)):
    ax.text(v + region_pop.max() * 0.01, i,
            f"{v / 1e6:,.0f} M  ({s:.1f}%)", va="center", fontweight="bold")

ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x / 1e6:,.0f} M"))
ax.set_xlim(0, region_pop.max() * 1.25)
ax.set_title(f"Distribution of World Population by Region, {YEAR}",
             fontsize=15, weight="bold")
ax.set_xlabel("Total population")
ax.set_ylabel("Region")
plt.tight_layout()
plt.savefig("task1_bar_chart.png", dpi=200)
plt.show()
