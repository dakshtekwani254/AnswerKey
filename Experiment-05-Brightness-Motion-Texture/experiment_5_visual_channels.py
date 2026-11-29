"""
Experiment 5: Visual Variables - Brightness, Orientation, Texture, and Motion
Dataset: sales.csv
Techniques demonstrated:
1. Brightness: Monochromatic gray palette reflecting sales magnitudes
2. Motion: Time-series animated monthly sales using FuncAnimation
3. Orientation: Matrix representation with imshow
4. Texture: Categorical hatch patterns using matplotlib Rectangle and Patch
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle, Patch

CSV_PATH = "sales.csv"

# Fallback synthetic dataset generation if sales.csv is missing
if not os.path.exists(CSV_PATH):
    print(f"'{CSV_PATH}' not found. Creating sample sales.csv...")
    np.random.seed(42)
    dates = pd.date_range(start="2023-01-01", periods=180, freq="D")
    regions = ["North", "South", "East", "West"]
    products = ["Electronics", "Furniture", "Clothing", "Toys"]
    categories = ["Tech", "Home", "Apparel", "Kids"]

    sample_df = pd.DataFrame({
        "date": np.random.choice(dates, 250),
        "Region": np.random.choice(regions, 250),
        "Product": np.random.choice(products, 250),
        "Products": np.random.choice(products, 250),
        "category": np.random.choice(categories, 250),
        "Total Amount": np.random.uniform(1000, 10000, 250),
        "Profit": np.random.uniform(100, 2500, 250),
        "DiscountRate": np.random.uniform(0.05, 0.35, 250)
    })
    sample_df.to_csv(CSV_PATH, index=False)
    df = sample_df
else:
    df = pd.read_csv(CSV_PATH, parse_dates=["date"])

df["date"] = pd.to_datetime(df["date"])
df["month"] = df["date"].dt.month
df["month_name"] = df["date"].dt.strftime("%b")

# 1. Brightness – regional sales bar plot
region_sales = (
    df.groupby("Region")["Total Amount"]
    .sum()
    .sort_values()
)

plt.figure(figsize=(8, 5))
sns.barplot(
    x=region_sales.index,
    y=region_sales.values,
    hue=region_sales.index,
    palette="Greys",
    legend=False
)
plt.title("Brightness: Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.ticklabel_format(style="plain", axis="y")
plt.tight_layout()
plt.show()

# 2. Motion – animated monthly sales line
monthly_sales = (
    df.groupby(df["date"].dt.to_period("M"))["Total Amount"]
    .sum()
    .reset_index()
)
monthly_sales["date"] = monthly_sales["date"].dt.to_timestamp()

fig, ax = plt.subplots(figsize=(10, 5))
ax.set_title("Motion: Animated Sales over Time")
ax.set_xlabel("Date")
ax.set_ylabel("Total Sales")
ax.set_xlim(monthly_sales["date"].min(), monthly_sales["date"].max())
ax.set_ylim(0, monthly_sales["Total Amount"].max() * 1.2)
line, = ax.plot([], [], color="blue", linewidth=3, marker="o")

def animate(i):
    x = monthly_sales["date"].iloc[:i+1]
    y = monthly_sales["Total Amount"].iloc[:i+1]
    line.set_data(x, y)
    return line,

animation = FuncAnimation(
    fig,
    animate,
    frames=len(monthly_sales),
    interval=500,
    repeat=False
)
plt.show()

# 3. Orientation – profit and discount pivot tables
if "Product" in df.columns and "Region" in df.columns:
    profit = df.pivot_table(
        index="Product",
        columns="Region",
        values="Profit",
        aggfunc="sum"
    )
    disc = df.pivot_table(
        index="Product",
        columns="Region",
        values="DiscountRate",
        aggfunc="mean"
    )
    disc = disc.reindex(index=profit.index, columns=profit.columns)

    fig, ax = plt.subplots(figsize=(8, 6))
    im = ax.imshow(profit.values, cmap="Greys", aspect="auto")
    plt.colorbar(im, label="Total Profit")
    plt.title("Profit Matrix")
    plt.xlabel("Region")
    plt.ylabel("Product")
    ax.set_xticks(range(len(profit.columns)))
    ax.set_xticklabels(profit.columns)
    ax.set_yticks(range(len(profit.index)))
    ax.set_yticklabels(profit.index)
    plt.tight_layout()
    plt.show()

# 4. Texture – hatch patterns
categories = list(df["category"].unique()) if "category" in df.columns else ["Cat1", "Cat2", "Cat3"]
regions = list(df["Region"].unique()) if "Region" in df.columns else ["North", "South", "East", "West"]
prod_col = "Products" if "Products" in df.columns else "Product"
products = list(df[prod_col].unique()) if prod_col in df.columns else ["Item A", "Item B"]

patterns = ["///", "...", "xxx", "\\\\", "OOO", "++"]
texture = {category: patterns[i % len(patterns)] for i, category in enumerate(categories)}

fig, ax = plt.subplots(figsize=(10, 6))
for _, row in df.head(40).iterrows():
    if row["Region"] in regions and row[prod_col] in products:
        x = regions.index(row["Region"])
        y = products.index(row[prod_col])
        square = Rectangle(
            (x, y), 0.9, 0.9,
            facecolor="white",
            edgecolor="black",
            hatch=texture.get(row.get("category", categories[0]), "//")
        )
        ax.add_patch(square)

ax.set_xlim(0, len(regions))
ax.set_ylim(0, len(products))
ax.set_xticks([i + 0.45 for i in range(len(regions))])
ax.set_xticklabels(regions)
ax.set_yticks([i + 0.45 for i in range(len(products))])
ax.set_yticklabels(products)
legend = [Patch(facecolor="white", edgecolor="black", hatch=texture[c], label=c) for c in categories]
ax.legend(handles=legend, title="Category", bbox_to_anchor=(1.05, 1), loc='upper left')
plt.title("Texture: Hatch Patterns Representation")
plt.tight_layout()
plt.show()
