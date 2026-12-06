
import csv
from pathlib import Path
from collections import Counter

# Locate the dataset
project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "01_Dataset" / "healthcare_enrollment_raw.csv"

# Read the CSV file
with open(file_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    data = list(reader)
    columns = reader.fieldnames

# 1. Check total records
print("TOTAL RECORDS:", len(data))

# 2. Check total columns
print("TOTAL COLUMNS:", len(columns))
print("COLUMN NAMES:", columns)

# 3. Check missing values
print("\nMISSING VALUES:")
for column in columns:
    missing = sum(
        1 for row in data
        if row[column] is None or row[column].strip() == ""
    )
    print(column, ":", missing)

# 4. Check duplicate Member IDs
member_ids = [
    row["Member_ID"]
    for row in data
    if row["Member_ID"].strip() != ""
]

duplicates = [
    member_id
    for member_id, count in Counter(member_ids).items()
    if count > 1
]

print("\nDUPLICATE MEMBER IDs:", len(duplicates))
print("Duplicate IDs:", duplicates)

# 5. Check invalid ages
invalid_ages = [
    row for row in data
    if not row["Age"].isdigit()
    or int(row["Age"]) < 18
    or int(row["Age"]) > 100
]

print("\nINVALID AGE RECORDS:", len(invalid_ages))

# 6. Final verification
print("\nDATASET VERIFICATION")
print("Expected records: 1000")
print("Actual records:", len(data))
print("Expected columns: 11")
print("Actual columns:", len(columns))
