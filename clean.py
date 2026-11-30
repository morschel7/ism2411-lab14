
# ISM2411 - Lab 14
# Clean a Messy Sales CSV
# Lucas Camargo Morschel


# Self-Assessment - Lab 14
#
# 1. I think deciding whether to fill missing values is the
# hardest because I don't want to change the data too much.
# Before filling anything, I'd want to know why the values
# are missing and how important they are to the analysis.
#
# 2. Yes, I think someone reading my code would understand
# my decisions. I explained why I dropped rows without
# order IDs or dates, filled missing quantities with the
# mean, and kept negative revenues because they are returns.
#
# 3. The biggest surprise was finding quantities of 9999.
# I didn't expect just three incorrect orders to make such
# a big difference. After removing them, the average
# quantity dropped from 11.56 to 5.17.


import pandas as pd

# Exercise 1 - Inspect the dataset

df = pd.read_csv("data/messy_sales.csv")

print("Original dataset shape:")
print(df.shape)

print("\nDataset information:")
df.info()

print("\nMissing values by column:")
print(df.isnull().sum())

print("\nPercentage of missing values:")
print((df.isnull().sum() / len(df) * 100).round(2))



# Exercise 1 - Data quality observations
#
# 1. Customer ID has 362 missing values (7.54%), so some
# sales cannot be linked to a specific customer.
#
# 2. Quantity Sold has 94 missing values (1.96%). It is
# stored as float64 instead of int64 because of the NaNs.
#
# 3. Unit Price is stored as a string instead of a float
# because the prices contain dollar signs.
#
# 4. Order ID has 31 missing values and Order Date has 25.
# These are important for identifying and dating orders.


# Exercise 2 - Standardize column names

df.columns = df.columns.str.lower().str.replace(" ", "_")

print("\nExercise 2 - Updated column names:")
print(df.columns.tolist())



# Exercise 3 - Handle missing values

print("\nExercise 3 - Handle missing values")
print("Shape before cleaning:", df.shape)

# Drop rows missing order ID or date because we need
# this information to identify and track each order.
df = df.dropna(subset=["order_id", "order_date"])

print("Shape after dropping rows:", df.shape)

# Fill missing quantities with the mean because only
# a small percentage is missing, and we want to keep
# these orders for the overall sales analysis.
df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].mean()
)

# Keep missing customer IDs and regions because
# those sales still happened and have useful data.

print("\nMissing values after cleaning:")
print(df.isnull().sum())



# Exercise 4 - Fix data types

print("\nExercise 4 - Fix data types")

# Convert order dates into datetime.
# Invalid dates become NaT instead of causing an error.
df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
)

print("Unparseable dates:", df["order_date"].isnull().sum())

# Remove dollar signs and commas from prices so
# they can be converted from strings to numbers.
df["unit_price"] = df["unit_price"].str.replace(
    "$", "", regex=False
)
df["unit_price"] = df["unit_price"].str.replace(
    ",", "", regex=False
).astype(float)

# Convert quantities to whole numbers now that
# the missing values have been filled.
df["quantity_sold"] = df["quantity_sold"].astype(int)

# Calculate revenue for each order.
# Negative prices are kept because they represent returns.
df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)

print("\nUpdated data types:")
print(df.dtypes)

print("\nFirst 5 rows with revenue:")
print(df.head())


# Exercise 5 - Check duplicates

print("\nExercise 5 - Check duplicates")

print("Shape before removing duplicates:", df.shape)

# Count duplicate rows to avoid counting the same
# sale more than once in our analysis.
duplicate_count = df.duplicated().sum()
print("Number of duplicate rows:", duplicate_count)

# Remove duplicate records so they do not
# inflate our sales totals.
df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)



# Exercise 6 - Descriptive statistics

print("\nExercise 6 - Descriptive Statistics")

# Check the statistics to find unusual values.
print("\nStatistics before removing outliers:")
print(df.describe())

# Look for orders with a quantity of 9999.
print("\nOrders with quantity_sold of 9999:")
print(df[df["quantity_sold"] == 9999])

# Check for negative revenues.
print("\nNumber of negative revenue orders:")
print((df["revenue"] < 0).sum())

# Remove quantity 9999 because it is a placeholder
# entered by mistake, not a real customer order.
df = df[df["quantity_sold"] != 9999].copy()

# Keep negative revenues because these represent
# customer returns and are real business transactions.

print("\nShape after removing placeholder quantities:")
print(df.shape)

print("\nStatistics after cleaning:")
print(df.describe())


# Exercise 6 - What I noticed
#
# 1. The maximum quantity was 9999, which seemed way too
# high compared to the other orders. It was probably a
# placeholder entered by mistake. I removed those 3 rows
# so they wouldn't make the sales numbers misleading.
#
# 2. The minimum revenue was -3268.00, and there were
# 85 negative revenue orders. These likely represent
# customer returns, so I kept them because the business
# actually lost that revenue.
#
# 3. After removing the fake quantities, the average
# quantity dropped from 11.56 to 5.17. This shows how
# just a few incorrect values can affect the results.


# Exercise 7 - Save the cleaned dataset

print("\nExercise 7 - Save cleaned CSV")

# Save the cleaned data without the extra index column.
df.to_csv("data/clean_sales.csv", index=False)

print("Successfully saved data/clean_sales.csv")

# Reload the CSV normally to check the data types.
# Dates are stored as text in CSV files.
check_df = pd.read_csv("data/clean_sales.csv")

print("\nData types after normal CSV reload:")
check_df.info()

# Reload again and tell pandas to recognize the dates.
# This will also be useful for Module 15.
check_df = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

print("\nData types after using parse_dates:")
check_df.info()

print("\nFinal cleaned dataset shape:")
print(check_df.shape)

