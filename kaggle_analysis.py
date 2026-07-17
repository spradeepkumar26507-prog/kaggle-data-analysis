import pandas as pd
import matplotlib.pyplot as plt

# =====================================
# Step 1: Load Dataset
# =====================================
# Replace with your dataset filename
df = pd.read_csv("sales_data.csv")

print("Original Dataset")
print(df.head())

print("\nColumns in Dataset:")
print(df.columns.tolist())

# =====================================
# Step 2: Clean Data
# =====================================

# Remove duplicate rows
df = df.drop_duplicates()

# Remove rows with missing values
df = df.dropna()

# Convert order_date to datetime
df["order_date"] = pd.to_datetime(df["order_date"])

print("\nDataset after Cleaning")
print(df.info())

# Save cleaned dataset
df.to_csv("cleaned_sales_data.csv", index=False)

# =====================================
# Step 3: Create Pivot Tables
# =====================================

# Revenue by Region
pivot_region = pd.pivot_table(
    df,
    values="revenue",
    index="region",
    aggfunc="sum"
)

print("\nRevenue by Region")
print(pivot_region)

# Revenue by Product Category
pivot_category = pd.pivot_table(
    df,
    values="revenue",
    index="product_category",
    aggfunc="sum"
)

print("\nRevenue by Product Category")
print(pivot_category)

# Monthly Revenue
df["Month"] = df["order_date"].dt.to_period("M")

pivot_month = pd.pivot_table(
    df,
    values="revenue",
    index="Month",
    aggfunc="sum"
)

print("\nMonthly Revenue")
print(pivot_month)

# Average Customer Rating by Region
pivot_rating = pd.pivot_table(
    df,
    values="customer_rating",
    index="region",
    aggfunc="mean"
)

print("\nAverage Customer Rating by Region")
print(pivot_rating)

# =====================================
# Step 4: Save Pivot Tables to Excel
# =====================================

with pd.ExcelWriter("Sales_Report.xlsx") as writer:
    df.to_excel(writer, sheet_name="Cleaned_Data", index=False)
    pivot_region.to_excel(writer, sheet_name="Revenue_by_Region")
    pivot_category.to_excel(writer, sheet_name="Revenue_by_Category")
    pivot_month.to_excel(writer, sheet_name="Monthly_Revenue")
    pivot_rating.to_excel(writer, sheet_name="Customer_Rating")

# =====================================
# Step 5: Bar Chart
# =====================================

pivot_region.plot(kind="bar", legend=False)

plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("bar_chart.png")
plt.show()

# =====================================
# Step 6: Line Chart
# =====================================

pivot_month.plot(kind="line", marker="o", legend=False)

plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.grid(True)
plt.tight_layout()
plt.savefig("line_chart.png")
plt.show()

# =====================================
# Step 7: Pie Chart
# =====================================

pivot_category.plot(
    kind="pie",
    y="revenue",
    autopct="%1.1f%%",
    figsize=(7,7),
    legend=False
)

plt.title("Revenue by Product Category")
plt.ylabel("")
plt.tight_layout()
plt.savefig("pie_chart.png")
plt.show()

# =====================================
# Step 8: Print Insights
# =====================================

print("\n========== INSIGHTS ==========")

print("\nHighest Revenue Region:")
print(pivot_region.idxmax())

print("\nHighest Revenue Category:")
print(pivot_category.idxmax())

print("\nHighest Monthly Revenue:")
print(pivot_month.idxmax())

print("\nAverage Customer Rating by Region:")
print(pivot_rating)

print("\nAnalysis Completed Successfully!")

print("\nGenerated Files:")
print("✔ cleaned_sales_data.csv")
print("✔ Sales_Report.xlsx")
print("✔ bar_chart.png")
print("✔ line_chart.png")
print("✔ pie_chart.png")