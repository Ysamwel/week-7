
"""
Data Analysis and Visualization Assignment
Objective:
- Load and analyze a dataset using pandas
- Create simple plots and charts with matplotlib
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris

# Task 1: Load and Explore Data

print("Loading dataset...")

# Load Iris dataset and convert to pandas DataFrame
iris = load_iris(as_frame=True)
df = iris.frame

# Show first rows
print("\nFirst 5 rows of the dataset:")
print(df.head())

# Info about data
print("\nDataset Info:")
print(df.info())

# Check missing values
print("\nMissing values per column:")
print(df.isnull().sum())

# Clean (drop NA if any)
df = df.dropna()

# Task 2: Basic Data Analysis

print("\n Basic Statistics:")
print(df.describe())

print("\n Mean values grouped by target (species):")
grouped = df.groupby("target").mean()
print(grouped)

# Task 3: Data Visualization

print("\n Creating visualizations...")

# Line chart
plt.plot(df.index, df["sepal length (cm)"], label="Sepal Length", color="blue")
plt.title("Sepal Length Trend")
plt.xlabel("Index")
plt.ylabel("Sepal Length (cm)")
plt.legend()
plt.savefig("line_chart.png")
plt.close()

# Bar chart
grouped["petal length (cm)"].plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Average Petal Length by Species")
plt.xlabel("Species (0 = Setosa, 1 = Versicolor, 2 = Virginica)")
plt.ylabel("Petal Length (cm)")
plt.savefig("bar_chart.png")
plt.close()

# Histogram
plt.hist(df["sepal width (cm)"], bins=20, color="orange", edgecolor="black")
plt.title("Distribution of Sepal Width")
plt.xlabel("Sepal Width (cm)")
plt.ylabel("Frequency")
plt.savefig("histogram.png")
plt.close()

# Scatter plot
plt.scatter(df["sepal length (cm)"], df["petal length (cm)"], alpha=0.7, c="green")
plt.title("Sepal Length vs Petal Length")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.savefig("scatter_plot.png")
plt.close()

print(" Visualizations saved as PNG files: line_chart.png, bar_chart.png, histogram.png, scatter_plot.png")

# Findings
print("\nFindings:")
print("- No missing values in the dataset.")
print("- Setosa has the smallest petals, Virginica the largest.")
print("- Histogram shows Sepal Width is roughly normally distributed.")
print("- Scatter plot shows a positive correlation between Sepal Length and Petal Length.")
