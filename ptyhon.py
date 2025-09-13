# ===========================================
# Assignment: Data Analysis & Visualization
# ===========================================

# --- Task 1: Load and Explore the Dataset ---

# Import required libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris

# Ensure plots display in Jupyter
 # %matplotlib inline   # Only needed in Jupyter notebooks


# Load the Iris dataset
try:
    iris = load_iris(as_frame=True)
    df = iris.frame
    print("Dataset loaded successfully!")
except FileNotFoundError:
    print("Error: File not found. Please check the dataset path.")
except Exception as e:
    print("An error occurred:", e)

# Display first 5 rows
print("\nFirst 5 rows of the dataset:")
print(df.head())

# Check data types and missing values
print("\nDataset Info:")
print(df.info())

print("\nMissing values in each column:")
print(df.isnull().sum())

# Clean dataset (Iris has no missing values, but for demonstration)
df = df.dropna()

# --- Task 2: Basic Data Analysis ---

# Basic statistics
print("\nSummary statistics:")
print(df.describe())

# Group by species and compute mean of numerical columns
group_means = df.groupby('target').mean()
print("\nMean values grouped by species (target):")
print(group_means)

# Replace target with actual species names for clarity
df['species'] = df['target'].map(dict(zip(range(3), iris.target_names)))

# Example observation
print("\nObservation: Setosa generally has smaller petal length compared to Virginica and Versicolor.")

# --- Task 3: Data Visualization ---

# 1. Line chart (using cumulative sum as an example for trend)
df[['sepal length (cm)', 'petal length (cm)']].cumsum().plot(figsize=(10,6))
plt.title("Cumulative Sum of Sepal & Petal Length")
plt.xlabel("Index")
plt.ylabel("Cumulative Value")
plt.legend()
plt.show()

# 2. Bar chart (average petal length per species)
df.groupby('species')['petal length (cm)'].mean().plot(kind='bar', figsize=(8,6))
plt.title("Average Petal Length by Species")
plt.xlabel("Species")
plt.ylabel("Average Petal Length (cm)")
plt.show()

# 3. Histogram (distribution of sepal length)
df['sepal length (cm)'].plot(kind='hist', bins=20, figsize=(8,6), color='skyblue', edgecolor='black')
plt.title("Distribution of Sepal Length")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Frequency")
plt.show()

# 4. Scatter plot (sepal length vs petal length)
plt.figure(figsize=(8,6))
sns.scatterplot(x='sepal length (cm)', y='petal length (cm)', hue='species', data=df)
plt.title("Sepal Length vs Petal Length")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.legend()
plt.show()

# --- Findings ---
print("\nFindings & Observations:")
print("- Setosa flowers have smaller petal length and width compared to the other species.")
print("- Virginica flowers have the largest petal length and width.")
print("- Sepal length and petal length show a positive correlation, especially for Virginica.")
print("- Histograms indicate that sepal length values are normally distributed around ~5-6 cm.")
