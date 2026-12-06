# Healthcare Insurance Enrollment & Eligibility Analysis

A portfolio project that uses Excel, MySQL, Python, and Power BI to examine synthetic insurance enrollment records, eligibility, coverage status, plans, carriers, and premiums.

| Folder | Contents |
|---|---|
| 01_Dataset | Raw synthetic sample |
| 02_Excel_Cleaning | Raw input and cleaned Excel workbook |
| 03_SQL_Analysis | MySQL queries and the CSV used for reporting |
| 04_Python_Analysis | Dataset generator, verification script, and analysis |
| 06_Project_Documentation | Business problem, questions, and Excel formula guide |

## Run the analysis

Install the Python dependencies with `python -m pip install -r requirements.txt`. From the repository root, run:

```sh
python 04_Python_Analysis/verify_dataset.py
python 04_Python_Analysis/healthcare_analysis.py
```

To run the SQL, import `03_SQL_Analysis/healthcare_enrollment_powerbi.csv` into the MySQL database `healthcare_insurance` as `enrollment_records`, then open and run `03_SQL_Analysis/Healthcare_Insurance_Analysis.sql`. Import the same CSV into Power BI to recreate the dashboard. The workspace-linked Power BI report file is separate from this release.

## Sample results

The reporting CSV contains 1,000 enrollment rows and 997 distinct nonblank member IDs. Of those rows, 319 are marked Eligible and 328 show Active coverage. The average monthly premium is $329.44 per row.

Eligibility and coverage are separate fields. Counts above describe fictional records and do not estimate real enrollment.

## Dataset versions

The generator creates a New York-only sample in `01_Dataset`. It overwrites that sample when run. The Excel input and reporting CSV are separate versions with five states. Use the checked-in reporting CSV to reproduce the dashboard figures.
## Power BI dashboard
![Healthcare Insurance Enrollment and Eligibility Dashboard](dashboard-preview.png)
