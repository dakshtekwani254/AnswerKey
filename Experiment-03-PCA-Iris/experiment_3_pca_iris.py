"""
Experiment 3: Principal Component Analysis (PCA) on Iris Dataset
Objective:
- Visualize feature relationships with pairplots
- Perform dimensionality reduction using PCA (4 features -> 3 components, 4 features -> 2 components)
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# 1. Load dataset
iris = load_iris()
df = pd.DataFrame(data=iris.data, columns=iris.feature_names)
df['target'] = iris.target
df['species'] = iris.target_names[iris.target]

print("Iris Dataset Preview:")
print(df.head())

# 2. Separate features and target
X = df.drop(columns=['target', 'species'])
y = df['species']

# 3. Standardization
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 4. Pairplot of original features
sns.pairplot(df.drop(columns='target'), hue='species')
plt.suptitle('Pairplot of Original Iris Features', y=1.02)
plt.show()

# 5. PCA: 4 features to 3 components
pca_3 = PCA(n_components=3)
X_pca_3 = pca_3.fit_transform(X_scaled)
df_pca_3 = pd.DataFrame(X_pca_3, columns=['PC1', 'PC2', 'PC3'])
df_pca_3['species'] = y
sns.pairplot(df_pca_3, hue='species')
plt.suptitle('PCA: 3 Components Pairplot', y=1.02)
plt.show()

# 6. PCA: 4 features to 2 components
pca_2 = PCA(n_components=2)
X_pca_2 = pca_2.fit_transform(X_scaled)
df_pca_2 = pd.DataFrame(X_pca_2, columns=['PC1', 'PC2'])
df_pca_2['species'] = y
sns.pairplot(df_pca_2, hue='species')
plt.suptitle('PCA: 2 Components Pairplot', y=1.02)
plt.show()

print("\nExplained Variance Ratio (2 components):", pca_2.explained_variance_ratio_)
