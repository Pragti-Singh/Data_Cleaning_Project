
raw_file = "data/raw/sales_data.csv"
cleaned_file = "cleaned/cleaned_data.csv"
report_file = "reports/sales_report.xlsx"
chart_file = "chart/sales_chart.png"


import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Paths
raw_file = "data/raw/sales_data.csv"
cleaned_file = "cleaned/cleaned_data.csv"
report_file = "reports/sales_report.xlsx"
chart_file = "chart/sales_chart.png"

print("=" * 50)
print("SMART DATA CLEANING & REPORTING SYSTEM")
print("=" * 50)
from pathlib import Path

Path("cleaned").mkdir(exist_ok=True)
Path("reports").mkdir(exist_ok=True)
Path("chart").mkdir(exist_ok=True)
from pathlib import Path

print("Current Folder =", Path.cwd())
print("Raw File Path =", raw_file)
print("Exists =", Path(raw_file).exists())
# Load Data
df = pd.read_csv(raw_file)

print(f"\nOriginal Records: {len(df)}")

# Missing Values
missing_values = df.isnull().sum().sum()

# Duplicates
duplicates = df.duplicated().sum()

# Fill Missing Sales
if "Sales" in df.columns:
    df["Sales"] = df["Sales"].fillna(df["Sales"].mean())

# Standardize City Names
if "City" in df.columns:
    df["City"] = df["City"].astype(str).str.title()

# Remove Duplicates
df = df.drop_duplicates()

# Save Cleaned Data
df.to_csv(cleaned_file, index=False)

# Data Quality Score
quality_score = round(
    (1 - ((missing_values + duplicates) / len(df))) * 100,
    2
)

print("\nDATA QUALITY REPORT")
print("-" * 30)
print(f"Missing Values Found : {missing_values}")
print(f"Duplicates Removed   : {duplicates}")
print(f"Final Records        : {len(df)}")
print(f"Quality Score        : {quality_score}%")

# Business Report
if "City" in df.columns and "Sales" in df.columns:

    city_sales = df.groupby("City")["Sales"].sum()

    total_sales = df["Sales"].sum()
    avg_sales = df["Sales"].mean()
    top_city = city_sales.idxmax()

    print("\nBUSINESS SUMMARY")
    print("-" * 30)
    print(f"Total Sales : ₹{total_sales:,.0f}")
    print(f"Average Sale: ₹{avg_sales:,.0f}")
    print(f"Top City    : {top_city}")

    # Excel Report
    city_sales.to_excel(report_file)

    # Bar Chart
plt.figure(figsize=(10, 6))
city_sales.sort_values(ascending=False).plot(kind="bar")

plt.title("Sales by City", fontsize=16)
plt.xlabel("City")
plt.ylabel("Total Sales")
plt.grid(axis="y", linestyle="--", alpha=0.7)

plt.tight_layout()
plt.savefig("chart/sales_bar_chart.png")
plt.close()

# Pie Chart
plt.figure(figsize=(8, 8))
city_sales.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Sales Distribution by City")
plt.ylabel("")

plt.tight_layout()
plt.savefig("chart/sales_pie_chart.png")
plt.close()
print("\nFILES GENERATED SUCCESSFULLY")
print(f"Cleaned Data : {cleaned_file}")
print(f"Excel Report : {report_file}")
print(f"Chart        : {chart_file}")
