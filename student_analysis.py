print("AVANI PROJECT 2 - VERSION 2")
import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder, "student-mat.csv")

data = pd.read_csv(file_path, sep=";")

# Select numerical columns
selected_data = data[
    ["studytime", "absences", "Medu", "Fedu", "G1", "G2", "G3"]
]

# Calculate correlations
correlation = selected_data.corr()

print("===== CORRELATION MATRIX =====")
print(correlation.round(2))

# Correlation with final grade
print("\n===== CORRELATION WITH FINAL GRADE =====")

grade_correlation = correlation["G3"].sort_values(
    ascending=False
)

print(grade_correlation)

# Create heatmap
plt.figure(figsize=(10, 7))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Correlation Between Student Performance Factors")
plt.tight_layout()

plt.savefig(
    os.path.join(folder, "correlation_heatmap.png")
)

plt.show()

print("\nCORRELATION ANALYSIS COMPLETED!")

# PARENT EDUCATION GRAPH

mother = data.groupby("Medu")["G3"].mean()
father = data.groupby("Fedu")["G3"].mean()

plt.figure(figsize=(9, 5))

mother.plot(
    marker="o",
    label="Mother's Education",
    color="blue"
)

father.plot(
    marker="s",
    label="Father's Education",
    color="orange"
)

plt.title("Parent Education vs Student Final Grades")
plt.xlabel("Parent Education Level")
plt.ylabel("Average Final Grade")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    os.path.join(folder, "parent_education_analysis.png")
)

plt.show()

print("Parent education graph saved successfully!")
print("AVANI TEST - PROGRAM IS RUNNING!")
