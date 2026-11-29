"""
Quick Reference: Common Data Visualization & Manipulation Code Patterns
Covers:
- Pandas CSV Reading, Inspection, Missing Value Handling, GroupBy, Sorting
- Matplotlib & Seaborn Visualizations (Bar, Pie, Histogram, Scatter, Pairplot)
- Scikit-Learn Standardization & PCA
- Common Plot Formatting
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# 1. Read CSV
# df = pd.read_csv("file.csv")

# Create demonstration DataFrame
df = pd.DataFrame({
    "Category": ["A", "B", "A", "C", "B", "A", "C", "D"],
    "Value": [10, 20, 15, 30, 25, 12, 28, 40],
    "X": [1, 2, 3, 4, 5, 6, 7, 8],
    "Y": [2, 4, 5, 8, 10, 11, 15, 16]
})

# 2. Inspect data
print("--- 2. Inspect Data ---")
print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns)
df.info()
print(df.describe())

# 3. Remove missing values
df_clean = df.dropna()

# 4. Count category frequency
print("\n--- 4. Category Frequency ---")
print(df["Category"].value_counts())

# 5. Group and aggregate
result = df.groupby("Category")["Value"].mean()
print("\n--- 5. GroupBy Mean ---")
print(result)

# 6. Sort
sorted_result = result.sort_values(ascending=False)
print("\n--- 6. Sorted Result ---")
print(sorted_result)

# 7. Bar chart
plt.figure()
df["Category"].value_counts().head(10).plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Bar Chart")
plt.xlabel("Category")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# 8. Pie chart
plt.figure()
df["Category"].value_counts().head(5).plot(kind="pie", autopct="%1.1f%%", startangle=90)
plt.title("Pie Chart")
plt.ylabel("")
plt.tight_layout()
plt.show()

# 9. Histogram
plt.figure()
df["Value"].plot(kind="hist", bins=20, color="orange", edgecolor="black")
plt.title("Histogram")
plt.xlabel("Value")
plt.tight_layout()
plt.show()

# 10. Scatter plot (Matplotlib)
plt.figure()
plt.scatter(df["X"], df["Y"], color="green")
plt.title("Plot Title")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.tight_layout()
plt.show()

# 11. Seaborn scatter plot
plt.figure()
sns.scatterplot(data=df, x="X", y="Y", hue="Category")
plt.title("Seaborn Scatter Plot")
plt.tight_layout()
plt.show()

# 12. Pairplot
# sns.pairplot(df, hue="Category")
# plt.show()

# 13. Standardization and PCA
numeric_data = df[["X", "Y", "Value"]]
X_scaled = StandardScaler().fit_transform(numeric_data)
X_pca = PCA(n_components=2).fit_transform(X_scaled)
print("\n--- 13. PCA (2 Components) ---")
print("Transformed shape:", X_pca.shape)

# 14. Formatting helper template
# plt.title("Plot Title")
# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")
# plt.legend()
# plt.tight_layout()
# plt.show()
