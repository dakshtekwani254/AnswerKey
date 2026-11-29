"""
Experiment 6: Multivariate Visualization (Olympics Dataset)
Visualizations:
1. Simplified Parallel Coordinates Plot
2. Simplified Radar Chart
3. Multivariate Glyph Grid Alternative (Bubble Scatter Plot)
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pandas.plotting import parallel_coordinates

CSV_PATH = "Olympics.csv"

# Load dataset or generate sample data if missing
if not os.path.exists(CSV_PATH):
    print(f"'{CSV_PATH}' not found. Generating sample Olympics dataset...")
    np.random.seed(42)
    sports = ["Athletics", "Swimming", "Gymnastics", "Basketball", "Cycling", "Rowing"]
    sexes = ["M", "F"]
    n = 300
    df = pd.DataFrame({
        "ID": range(1, n + 1),
        "Sport": np.random.choice(sports, n),
        "Sex": np.random.choice(sexes, n),
        "Age": np.random.normal(26, 4, n).clip(16, 45),
        "Height": np.random.normal(178, 10, n).clip(150, 215),
        "Weight": np.random.normal(72, 12, n).clip(45, 120),
        "Year": np.random.choice([1980, 1990, 2000, 2010, 2020], n)
    })
else:
    df = pd.read_csv(CSV_PATH)
    if "Sports" in df.columns and "Sport" not in df.columns:
        df["Sport"] = df["Sports"]

# 1. Simplified Parallel Coordinates Plot
data_pc = df.groupby(["Sport", "Sex"]).agg(
    Age=("Age", "mean"),
    Height=("Height", "mean"),
    Weight=("Weight", "mean")
).reset_index()

plt.figure(figsize=(10, 6))
parallel_coordinates(
    data_pc,
    class_column="Sex",
    cols=["Age", "Height", "Weight"],
    color=["blue", "red"]
)
plt.title("Parallel Coordinates Plot (Olympic Athletes)")
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()

# 2. Simplified Radar Chart
data_radar = df.groupby("Sport").agg(
    Age=("Age", "mean"),
    Height=("Height", "mean"),
    Weight=("Weight", "mean")
)
data_radar = data_radar.loc[data_radar.index[:5]]
# Normalize for uniform radar scaling
data_norm = (data_radar - data_radar.min()) / (data_radar.max() - data_radar.min() + 1e-9)

categories = data_norm.columns.tolist()
angles = np.linspace(0, 2 * np.pi, len(categories), endpoint=False).tolist()
angles += angles[:1]

plt.figure(figsize=(7, 7))
ax = plt.subplot(polar=True)
for sport in data_norm.index:
    values = data_norm.loc[sport].tolist()
    values += values[:1]
    ax.plot(angles, values, label=sport)
    ax.fill(angles, values, alpha=0.1)

ax.set_xticks(angles[:-1])
ax.set_xticklabels(categories)
ax.legend(bbox_to_anchor=(1.1, 1.1))
plt.title("Radar Chart of Sports", y=1.08)
plt.tight_layout()
plt.show()

# 3. Simplified Glyph Grid Alternative: Bubble scatterplot
df["BMI"] = df["Weight"] / ((df["Height"] / 100) ** 2)
df["Decade"] = (df["Year"] // 10) * 10
data_glyph = df.groupby(["Sport", "Decade"]).agg(
    Athletes=("ID", "nunique"),
    Age=("Age", "mean"),
    BMI=("BMI", "mean")
).reset_index()

plt.figure(figsize=(12, 7))
sns.scatterplot(
    data=data_glyph,
    x="Decade",
    y="Sport",
    size="Athletes",
    hue="Age",
    sizes=(30, 500),
    palette="viridis"
)
plt.title("Multivariate Glyph Visualization (Decade vs Sport)")
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()
