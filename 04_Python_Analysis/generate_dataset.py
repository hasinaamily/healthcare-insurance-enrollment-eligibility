
import csv
import random
from datetime import date, timedelta
from pathlib import Path

# ==========================================
# 1. SET UP THE PROJECT LOCATION
# ==========================================

# Find the main project folder automatically
project_folder = Path(__file__).resolve().parent.parent

# Save the CSV inside the Dataset folder
output_file = project_folder / "01_Dataset" / "healthcare_enrollment_raw.csv"

# Make sure random results are reproducible
random.seed(42)


# ==========================================
# 2. DEFINE OUR SAMPLE DATA
# ==========================================

insurance_plans = [
    "Medicaid",
    "Medicare Advantage",
    "Medigap",
    "Part D",
    "Commercial"
]

carriers = [
    "Healthfirst",
    "MetroPlus",
    "Aetna",
    "UnitedHealthcare",
    "Fidelis Care",
    "WellCare"
]

genders = ["Female", "Male", "Other"]

eligibility_statuses = [
    "Eligible",
    "Ineligible",
    "Pending"
]

coverage_statuses = [
    "Active",
    "Pending",
    "Terminated"
]


# ==========================================
# 3. DEFINE THE DATASET COLUMNS
# ==========================================

columns = [
    "Member_ID",
    "Age",
    "Gender",
    "State",
    "Insurance_Plan",
    "Carrier",
    "Enrollment_Date",
    "Eligibility_Status",
    "Coverage_Status",
    "Monthly_Premium",
    "Renewal_Date"
]


# ==========================================
# 4. GENERATE 1,000 FICTIONAL RECORDS
# ==========================================

records = []
created_ids = []

for i in range(1000):

    # Generate member ID
    member_id = f"M{1000 + i}"

    # Introduce a few duplicate IDs
    if created_ids and random.random() < 0.01:
        member_id = random.choice(created_ids)

    # Introduce a few missing IDs
    if random.random() < 0.005:
        member_id = ""

    created_ids.append(f"M{1000 + i}")

    # Generate age
    age = random.randint(18, 89)

    # Introduce invalid ages
    if random.random() < 0.01:
        age = random.choice([15, 105])

    # Generate gender
    gender = random.choice(genders)

    # Generate insurance plan
    plan = random.choice(insurance_plans)

    # Introduce inconsistent plan names
    if random.random() < 0.02 and plan == "Medicaid":
        plan = "medicaid"

    # Generate carrier
    carrier = random.choice(carriers)

    # Introduce missing carrier information
    if random.random() < 0.01:
        carrier = ""

    # Generate enrollment date
    start_date = date(2025, 1, 1)
    end_date = date(2026, 11, 1)

    days_between = (end_date - start_date).days

    enrollment_date = (
        start_date + timedelta(days=random.randint(0, days_between))
    )

    # Introduce missing enrollment dates
    if random.random() < 0.01:
        enrollment_date_text = ""
        renewal_date_text = ""
    else:
        enrollment_date_text = enrollment_date.isoformat()

        renewal_date = enrollment_date + timedelta(
            days=random.randint(180, 365)
        )

        renewal_date_text = renewal_date.isoformat()

    # Generate eligibility status
    eligibility = random.choice(eligibility_statuses)

    # Introduce missing eligibility status
    if random.random() < 0.02:
        eligibility = ""

    # Generate coverage status
    coverage = random.choice(coverage_statuses)

    # Generate monthly premium
    if plan in ["Medicaid"]:
        premium = 0
    elif plan == "Medicare Advantage":
        premium = random.randint(0, 200)
    elif plan == "Medigap":
        premium = random.randint(100, 350)
    elif plan == "Part D":
        premium = random.randint(10, 100)
    else:
        premium = random.randint(100, 500)

    # Create one member record
    record = {
        "Member_ID": member_id,
        "Age": age,
        "Gender": gender,
        "State": "NY",
        "Insurance_Plan": plan,
        "Carrier": carrier,
        "Enrollment_Date": enrollment_date_text,
        "Eligibility_Status": eligibility,
        "Coverage_Status": coverage,
        "Monthly_Premium": premium,
        "Renewal_Date": renewal_date_text
    }

    # Add record to the dataset
    records.append(record)


# ==========================================
# 5. EXPORT DATA TO A CSV FILE
# ==========================================

with open(output_file, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(file, fieldnames=columns)

    writer.writeheader()

    writer.writerows(records)


# ==========================================
# 6. DISPLAY RESULTS
# ==========================================

print("Healthcare insurance dataset created successfully!")

print("Total records:", len(records))

print("Total columns:", len(columns))

print("Saved file:", output_file)
