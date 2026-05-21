"""
Project: Data Cleaning & Reporting Automation

Description:
This project automates data cleaning and reporting workflows using Python.
It handles missing values, duplicate records, inconsistent data formatting,
and generates automated reports with visual summaries.

Technologies Used:
- Python
- Pandas
- Matplotlib
"""

import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------------
# LOAD DATASET
# -----------------------------------

df = pd.read_csv("raw_data/sales_data.csv")

print("Original Data:")
print(df)

# -----------------------------------
# DATA CLEANING
# -----------------------------------

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing names
df["Name"] = df["Name"].fillna("Unknown")

# Convert Sales column to numeric
df["Sales"] = pd.to_numeric(df["Sales"], errors='coerce')

# Fill missing sales with average sales
average_sales = df["Sales"].mean()
df["Sales"] = df["Sales"].fillna(average_sales)

# Standardize city names
df["City"] = df["City"].str.title()

# -----------------------------------
# SAVE CLEANED DATA
# -----------------------------------

df.to_csv("cleaned_data/cleaned_sales_data.csv", index=False)

# -----------------------------------
# GENERATE SUMMARY REPORT
# -----------------------------------

total_sales = df["Sales"].sum()
average_sales = df["Sales"].mean()
highest_sales = df["Sales"].max()
lowest_sales = df["Sales"].min()

report = f"""
DATA CLEANING & REPORTING AUTOMATION
------------------------------------

Total Records: {len(df)}

Total Sales: {total_sales}

Average Sales: {average_sales}

Highest Sales: {highest_sales}

Lowest Sales: {lowest_sales}

Cities Present:
{df['City'].unique()}
"""

with open("reports/summary_report.txt", "w") as file:
    file.write(report)

# -----------------------------------
# CREATE BAR CHART
# -----------------------------------

city_sales = df.groupby("City")["Sales"].sum()

plt.figure(figsize=(6,4))

city_sales.plot(
    kind='bar',
    color=['skyblue', 'orange']
)

plt.title("Sales by City")
plt.xlabel("City")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig("reports/sales_chart.png")

# -----------------------------------
# CREATE PIE CHART
# -----------------------------------

plt.figure(figsize=(5,5))

city_sales.plot(
    kind='pie',
    autopct='%1.1f%%'
)

plt.ylabel("")

plt.title("Sales Distribution by City")

plt.tight_layout()

plt.savefig("reports/pie_chart.png")

# -----------------------------------
# SHOW CHARTS
# -----------------------------------

plt.show()

print("\nProject Completed Successfully!")
print("Cleaned dataset saved in cleaned_data folder")
print("Reports and charts saved in reports folder")