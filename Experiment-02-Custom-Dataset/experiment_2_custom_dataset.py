"""
Experiment 2: Custom Dataset and Visualization
1. Collect process task list using collect_tasks.bat into tasks.csv
2. Clean and format CSV data
3. Visualizations:
   - Bar chart: Top 10 frequent processes
   - Pie chart: Top 5 processes distribution
   - Bar chart: Top 10 processes by average memory usage
   - Histogram: Memory usage distribution
"""

import os
import subprocess
import pandas as pd
import matplotlib.pyplot as plt

CSV_FILE = "tasks.csv"

# If tasks.csv does not exist, run a quick snapshot of tasklist
if not os.path.exists(CSV_FILE):
    print(f"'{CSV_FILE}' not found. Capturing current process snapshot...")
    try:
        output = subprocess.check_output(["tasklist", "/fo", "csv"], text=True)
        with open(CSV_FILE, "w", encoding="utf-8") as f:
            f.write(output)
    except Exception as e:
        print(f"Could not execute tasklist: {e}. Generating sample data...")
        with open(CSV_FILE, "w", encoding="utf-8") as f:
            f.write('"Image Name","PID","Session Name","Session#","Mem Usage"\n')
            f.write('"chrome.exe","1024","Console","1","150,000 K"\n')
            f.write('"python.exe","2048","Console","1","50,000 K"\n')
            f.write('"code.exe","4096","Console","1","220,000 K"\n')
            f.write('"explorer.exe","512","Console","1","95,000 K"\n')
            f.write('"svchost.exe","128","Services","0","25,000 K"\n')

# PYTHON – read and clean CSV:
df = pd.read_csv(CSV_FILE)
df = df[df['Mem Usage'] != 'Mem Usage']
df['Mem Usage'] = df['Mem Usage'].astype(str).str.replace(',', '', regex=True)
df['Mem Usage'] = df['Mem Usage'].astype(str).str.replace('K', '', regex=True)
df['Mem Usage'] = pd.to_numeric(df['Mem Usage'], errors='coerce')
df = df.dropna(subset=['Mem Usage'])
df['Mem Usage'] = df['Mem Usage'].astype(int)

print("Cleaned Process Data Preview:")
print(df.head())

# 1. Bar chart – top 10 frequent processes
top_process = df['Image Name'].value_counts().head(10)
plt.figure(figsize=(10, 5))
top_process.plot(kind='bar', color='steelblue', edgecolor='black')
plt.xlabel('Process Name')
plt.ylabel('Frequency')
plt.title('Top 10 Most Frequent Process')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()

# 2. Pie chart – top 5 processes
top_process_pie = df['Image Name'].value_counts().head(5)
plt.figure(figsize=(7, 7))
top_process_pie.plot(kind='pie', autopct='%1.1f%%', startangle=140)
plt.ylabel('')
plt.title('TOP 5 process distribution')
plt.tight_layout()
plt.show()

# 3. GroupBy – average memory usage
top_mem = (
    df.groupby('Image Name')['Mem Usage']
    .mean()
    .sort_values(ascending=False)
    .head(10)
)
plt.figure(figsize=(10, 5))
top_mem.plot(kind='bar', color='coral', edgecolor='black')
plt.xlabel('Process Name')
plt.ylabel('Avg. Memory (KB)')
plt.title('Top Process by Memory Usage')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()

# 4. Histogram – memory distribution
plt.figure(figsize=(10, 5))
df['Mem Usage'].plot(kind='hist', bins=50, color='seagreen', edgecolor='black')
plt.xlabel('Memory Usage (KB)')
plt.title('Memory Usage Distribution')
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()
