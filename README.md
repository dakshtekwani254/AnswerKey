# Data Visualization Lab – Complete Practical Codes (Experiments 1–8)

Repository containing cleaned, well-structured, and executable Python scripts and tools for the **Data Visualization Lab Practical Revision Compilation**.

---

## Directory Structure

```
.
├── Experiment-01-Scatter-Plots/
│   └── experiment_1_scatter_plots.py       # Boston Housing attribute scatter plots
├── Experiment-02-Custom-Dataset/
│   ├── collect_tasks.bat                   # Batch script to log running processes 50x
│   └── experiment_2_custom_dataset.py      # Process CSV cleaner & visualizations (Bar, Pie, Hist, GroupBy)
├── Experiment-03-PCA-Iris/
│   └── experiment_3_pca_iris.py            # Iris dataset pairplots and 3D / 2D PCA reduction
├── Experiment-04-Visual-Variables-Titanic/
│   └── experiment_4_visual_variables_titanic.py # 4 visual variables (position, hue, style, size)
├── Experiment-05-Brightness-Motion-Texture/
│   └── experiment_5_visual_channels.py     # Brightness, FuncAnimation motion, imshow matrix, hatch textures
├── Experiment-06-Multivariate-Olympics/
│   └── experiment_6_multivariate_olympics.py # Parallel coordinates, radar chart, glyph bubble plot
├── Experiment-07-Indian-Airport-Maps/
│   └── experiment_7_indian_airport_maps.py # Folium maps: Point, Cluster, HeatMap, Choropleth, Flow
├── Experiment-08-Text-Visualization/
│   └── experiment_8_text_visualization.py  # Constitution of India: Tag Cloud, Word Cloud, Scatter, Word Tree
└── Quick-Reference/
    └── quick_reference_snippets.py         # Standard cheatsheet patterns for pandas, matplotlib, seaborn, scikit-learn
```

---

## Experiments Overview

### 1. Experiment 1 – Scatter Plots (Boston Housing)
- **Goal:** Analyze the relationship between home values (`medv`) and various predictors (`rm`, `crim`, `dis`, `tax`, `age`).
- **File:** `Experiment-01-Scatter-Plots/experiment_1_scatter_plots.py`
- **Dataset:** `BostonHousing.csv` (includes automatic fallback loader).

### 2. Experiment 2 – Custom Dataset Collection & Visualization
- **Goal:** Collect system process usage in real-time, clean the memory strings into numbers, and plot distributions.
- **Files:**
  - `Experiment-02-Custom-Dataset/collect_tasks.bat`: Windows batch script running `tasklist` 50 times.
  - `Experiment-02-Custom-Dataset/experiment_2_custom_dataset.py`: Parses and cleans `tasks.csv`, plotting top 10 frequent processes, top 5 process pie chart, mean memory usage by process, and overall memory distribution.

### 3. Experiment 3 – Principal Component Analysis (Iris)
- **Goal:** Standardize iris features, visualize high-dimensional relationships with pairplots, and reduce 4 dimensions down to 3 and 2 principal components.
- **File:** `Experiment-03-PCA-Iris/experiment_3_pca_iris.py`
- **Dataset:** Built-in `sklearn.datasets.load_iris`.

### 4. Experiment 4 – Four Visual Variables (Titanic)
- **Goal:** Encode four distinct variables simultaneously onto a single chart:
  - **Position (X & Y):** Age and Fare
  - **Color / Hue:** Gender and survival (`sex_alive`)
  - **Marker Style:** Embarkation Town (`embark_town`)
  - **Marker Size:** Siblings / Spouses aboard (`sibsp`)
- **File:** `Experiment-04-Visual-Variables-Titanic/experiment_4_visual_variables_titanic.py`

### 5. Experiment 5 – Visual Channels: Brightness, Orientation, Texture, Motion
- **Goal:** Explore secondary visual channels:
  - **Brightness:** Grayscale shade mapping of total sales.
  - **Motion:** Time-lapse animated monthly sales trajectory via `FuncAnimation`.
  - **Orientation:** Matrix visualization with `imshow`.
  - **Texture:** Distinct categorical hatch patterns (`///`, `xxx`, `OOO`, etc.).
- **File:** `Experiment-05-Brightness-Motion-Texture/experiment_5_visual_channels.py`

### 6. Experiment 6 – Multivariate Visualization (Olympics)
- **Goal:** Visualizing multi-attribute athletic data:
  - Parallel coordinates across Age, Height, Weight.
  - Polar radar chart normalized across sports.
  - Glyph grid alternative: Decade vs Sport bubble scatter plot.
- **File:** `Experiment-06-Multivariate-Olympics/experiment_6_multivariate_olympics.py`

### 7. Experiment 7 – Indian Airport Maps (Folium)
- **Goal:** Geospatial analysis with interactive maps saved to HTML:
  - Circle marker point maps.
  - Marker clusters.
  - Geographic density heatmaps.
  - State choropleths.
  - Flight route flow lines.
- **File:** `Experiment-07-Indian-Airport-Maps/experiment_7_indian_airport_maps.py`

### 8. Experiment 8 – Text Visualization (Constitution of India)
- **Goal:** Unstructured text analytics:
  - HTML/CSS responsive Tag Cloud.
  - Word Cloud generated with colormaps.
  - Rank-frequency text scatter plot.
  - Word tree sentence filter for target root words.
- **File:** `Experiment-08-Text-Visualization/experiment_8_text_visualization.py`

---

## Requirements

Install the required Python libraries using pip:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn folium wordcloud
```
