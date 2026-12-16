
# THIRANEX DATA SCIENCE INTERNSHIP
# Employee Data Cleaning and Visualization

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "dataset" / "raw_data.csv"
OUTPUT_PATH = BASE_DIR / "dataset" / "cleaned_data.csv"
CHART_PATH = BASE_DIR / "visualizations"

CHART_PATH.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")

# 1. Load dataset
df = pd.read_csv(DATA_PATH, sep="\t")

df.replace(r"^\s*$", np.nan, regex=True, inplace=True)
df.dropna(how="all", inplace=True)

print("Original Dataset:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe(include="all"))

# 2. Clean column names
df.columns = df.columns.str.strip()

df["Name"] = df["Name"].astype("string").str.strip()
df["Department"] = df["Department"].astype("string").str.strip()

# 3. Convert data types
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")

df["Join_Date"] = pd.to_datetime(
    df["Join_Date"],
    format="mixed",
    errors="coerce"
)

# 4. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

plt.figure(figsize=(8, 5))
df.isnull().sum().plot(kind="bar")
plt.title("Missing Values in Employee Dataset")
plt.xlabel("Columns")
plt.ylabel("Missing Count")
plt.tight_layout()
plt.savefig(CHART_PATH / "missing_values.png")
plt.close()

# 5. Remove exact duplicate rows
print("\nDuplicate Rows:", df.duplicated().sum())

df.drop_duplicates(inplace=True)

# 6. Detect salary outliers using IQR
q1 = df["Salary"].quantile(0.25)
q3 = df["Salary"].quantile(0.75)
iqr = q3 - q1

lower_limit = q1 - 1.5 * iqr
upper_limit = q3 + 1.5 * iqr

df["Salary_Outlier"] = (
    (df["Salary"] < lower_limit) |
    (df["Salary"] > upper_limit)
)

print("\nOutlier Records:")
print(df[df["Salary_Outlier"]][["Name", "Salary"]])

plt.figure(figsize=(8, 5))
sns.boxplot(x=df["Salary"].dropna())
plt.title("Salary Outlier Detection")
plt.tight_layout()
plt.savefig(CHART_PATH / "outlier_analysis.png")
plt.close()

# 7. Handle missing values
df["Age"] = df["Age"].fillna(df["Age"].median())

normal_salaries = df.loc[
    (~df["Salary_Outlier"]) & df["Salary"].notna()
]

department_medians = normal_salaries.groupby(
    "Department"
)["Salary"].median()

overall_median = normal_salaries["Salary"].median()

def fill_salary(row):
    if pd.isna(row["Salary"]):
        return department_medians.get(
            row["Department"], overall_median
        )
    return row["Salary"]

df["Salary"] = df.apply(fill_salary, axis=1)

# 8. Extract joining year
df["Join_Year"] = df["Join_Date"].dt.year

# 9. Department analysis
print("\nEmployees by Department:")
print(df["Department"].value_counts())

print("\nAverage Salary by Department:")
print(df.groupby("Department")["Salary"].mean())

# 10. Department count visualization
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Department", hue="Department", legend=False)
plt.title("Employee Count by Department")
plt.tight_layout()
plt.savefig(CHART_PATH / "department_count.png")
plt.close()

# 11. Salary distribution
normal_df = df[~df["Salary_Outlier"]]

plt.figure(figsize=(8, 5))
sns.histplot(data=normal_df, x="Salary", kde=True)
plt.title("Salary Distribution")
plt.tight_layout()
plt.savefig(CHART_PATH / "salary_distribution.png")
plt.close()

# 12. Age distribution
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="Age", kde=True)
plt.title("Employee Age Distribution")
plt.tight_layout()
plt.savefig(CHART_PATH / "age_distribution.png")
plt.close()

# 13. Department-wise salary
plt.figure(figsize=(8, 5))
sns.barplot(
    data=normal_df,
    x="Department",
    y="Salary",
    hue="Department",
    legend=False,
    errorbar=None
)
plt.title("Average Salary by Department")
plt.tight_layout()
plt.savefig(CHART_PATH / "department_salary.png")
plt.close()

# 14. Joining year analysis
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Join_Year", hue="Join_Year", legend=False)
plt.title("Employee Joining Year Analysis")
plt.tight_layout()
plt.savefig(CHART_PATH / "joining_year.png")
plt.close()

# 15. Save cleaned dataset
df.to_csv(OUTPUT_PATH, index=False)

print("\nFinal Dataset:")
print(df.head())

print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nCleaned dataset saved successfully!")
print("All visualizations saved successfully!")
