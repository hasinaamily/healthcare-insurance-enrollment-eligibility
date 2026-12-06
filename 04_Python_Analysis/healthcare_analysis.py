from pathlib import Path

# Import Pandas for data analysis
import pandas as pd

# Import NumPy for numerical calculations
import numpy as np

print("Libraries imported successfully!")
# Load the cleaned healthcare dataset
# Load only the 11 required healthcare columns
df = pd.read_csv(
    Path(__file__).resolve().parents[1] / "03_SQL_Analysis" / "healthcare_enrollment_powerbi.csv",
    usecols=range(11)
)

# Display the first 10 records
print(df.head(10))
# Check the number of rows and columns
print(df.shape)

# Check column names
print(df.columns)

# Check dataset information
print(df.info())
# Count missing values in each column
print(df.isnull().sum())
# Count members by insurance plan
plan_count = df["Insurance_Plan"].value_counts()

print(plan_count)
# Count members by carrier
carrier_count = df["Carrier"].value_counts()

print(carrier_count)
# Calculate average monthly premium
print("Average Premium:", df["Monthly_Premium"].mean())

# Calculate highest monthly premium
print("Highest Premium:", df["Monthly_Premium"].max())

# Calculate lowest monthly premium
print("Lowest Premium:", df["Monthly_Premium"].min())

# Calculate total monthly premiums
print("Total Premium:", df["Monthly_Premium"].sum())
# Check the number of rows and columns
print(df.shape)

# Check column names
print(df.columns)

# Check dataset information
print(df.info())

# Check missing values
print(df.isnull().sum())
# Verify dataset dimensions
print("Dataset Shape:", df.shape)

# Display all column names
print("Column Names:")
print(df.columns.tolist())
# Check how Python reads the CSV file
print("Dataset Shape:", df.shape)

# Display the first 20 column names
print("Column Names:")
print(df.columns.tolist()[:20])

# Display the first 2 records
print(df.head(2))
print("Dataset Shape:", df.shape)

print("Column Names:")
print(df.columns.tolist())
# Check missing values in each column
missing_values = df.isnull().sum()

print("Missing Values by Column:")
print(missing_values)
# Check for completely duplicated rows
duplicate_rows = df.duplicated().sum()

print("Duplicate Rows:", duplicate_rows)
# Check repeated Member IDs
duplicate_ids = df[df["Member_ID"].duplicated(keep=False)]

print("Repeated Member IDs:")
print(duplicate_ids["Member_ID"].value_counts())
# Count members by insurance plan
plan_counts = df["Insurance_Plan"].value_counts()

print("Members by Insurance Plan:")
print(plan_counts)
# Count members by carrier
carrier_counts = df["Carrier"].value_counts()

print("Members by Carrier:")
print(carrier_counts)
# Count members by eligibility status
eligibility_counts = df["Eligibility_Status"].value_counts()

print("Members by Eligibility Status:")
print(eligibility_counts)
# Count members by coverage status
coverage_counts = df["Coverage_Status"].value_counts()

print("Members by Coverage Status:")
print(coverage_counts)
# Analyze member ages
print("Average Age:", df["Age"].mean())
print("Highest Age:", df["Age"].max())
print("Lowest Age:", df["Age"].min())
# Calculate average monthly premium by insurance plan
avg_premium_by_plan = df.groupby("Insurance_Plan")["Monthly_Premium"].mean()

print("Average Monthly Premium by Insurance Plan:")
print(avg_premium_by_plan.round(2))
# Step 14: Average premium by insurance plan
avg_premium_by_plan = df.groupby("Insurance_Plan")["Monthly_Premium"].mean()

print("\nAverage Premium by Insurance Plan:")
print(avg_premium_by_plan.round(2))
# Step 15: Average premium by carrier
avg_premium_by_carrier = df.groupby("Carrier")["Monthly_Premium"].mean()

print("\nAverage Premium by Carrier:")
print(avg_premium_by_carrier.round(2))
# Step 16: Overall premium statistics
print("\nOverall Premium Analysis:")
print("Average Premium:", round(df["Monthly_Premium"].mean(), 2))
print("Highest Premium:", df["Monthly_Premium"].max())
print("Lowest Premium:", df["Monthly_Premium"].min())
print("Total Premium:", round(df["Monthly_Premium"].sum(), 2))
# Step 17: Create age groups
df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[17, 30, 45, 60, 100],
    labels=["18-30", "31-45", "46-60", "61+"]
)

age_group_counts = df["Age_Group"].value_counts().sort_index()

print("\nMembers by Age Group:")
print(age_group_counts)
