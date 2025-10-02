# Data Analysis and Visualization Assignment

This project is a simple data analysis and visualization assignment written in **Python**.  
It uses the famous **Iris dataset** to demonstrate data cleaning, basic analysis, and plotting with `matplotlib`.

---

## Requirements

Install the required libraries before running the script:

```bash
pip install pandas matplotlib seaborn scikit-learn

## Run the script in your terminal:

python data_analysis_assignment.py

# What the Script Does

Loads the dataset (Iris flower dataset from scikit-learn).

Cleans the data (checks and removes missing values).

Performs basic analysis:

Summary statistics (.describe())

Grouped mean values by species

Creates visualizations (saved as PNG files):

Line chart → line_chart.png

Bar chart → bar_chart.png

Histogram → histogram.png

Scatter plot → scatter_plot.png

Findings printed in terminal (correlations, distributions, etc.)

##Files in This Repo

data_analysis_assignment.py → Main Python script

line_chart.png → Sepal length trend

bar_chart.png → Average petal length by species

histogram.png → Sepal width distribution

scatter_plot.png → Sepal vs petal length correlation

## Example Findings

No missing values were found.

Setosa has the smallest petals, Virginica the largest.

Sepal width is roughly normally distributed.

Sepal length and petal length are positively correlated.

## Author: Yvonne Samwel
