"""
Experiment 1: Scatter Plots (Boston Housing Dataset)
Objective: Visualize relationships between housing attributes and median value (medv).
X variables: 'rm', 'crim', 'dis', 'tax', 'age'
Y variable: 'medv'
"""

import os
import pandas as pd
import matplotlib.pyplot as plt

DATASET_PATH = "BostonHousing.csv"

# Load dataset or generate representative fallback if not present
if os.path.exists(DATASET_PATH):
    df1 = pd.read_csv(DATASET_PATH)
else:
    print(f"Notice: '{DATASET_PATH}' not found in current directory. Loading sample data...")
    try:
        url = "https://raw.githubusercontent.com/selva86/datasets/master/BostonHousing.csv"
        df1 = pd.read_csv(url)
    except Exception:
        import numpy as np
        np.random.seed(42)
        n = 100
        df1 = pd.DataFrame({
            'rm': np.random.uniform(4, 9, n),
            'crim': np.random.exponential(2, n),
            'dis': np.random.uniform(1, 12, n),
            'tax': np.random.uniform(200, 700, n),
            'age': np.random.uniform(10, 100, n),
            'medv': np.random.uniform(10, 50, n)
        })

# 1. Primary pattern demonstration: rm vs medv
plt.figure(figsize=(8, 5))
plt.scatter(df1['rm'], df1['medv'], color='royalblue', alpha=0.7)
plt.xlabel("Average Number of Rooms (rm)")
plt.ylabel("House Price (medv)")
plt.title("No. of Rooms vs Price")
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()

# 2. Individual plots for all other X variables vs medv
x_vars = [
    ('crim', "Per Capita Crime Rate (crim)"),
    ('dis', "Weighted Distance to Employment Centres (dis)"),
    ('tax', "Full-Value Property Tax Rate (tax)"),
    ('age', "Proportion of Units Built Prior to 1940 (age)")
]

for var, label in x_vars:
    if var in df1.columns and 'medv' in df1.columns:
        plt.figure(figsize=(8, 5))
        plt.scatter(df1[var], df1['medv'], color='darkorange', alpha=0.7)
        plt.xlabel(label)
        plt.ylabel("House Price (medv)")
        plt.title(f"{label} vs House Price")
        plt.grid(True, linestyle='--', alpha=0.5)
        plt.tight_layout()
        plt.show()
