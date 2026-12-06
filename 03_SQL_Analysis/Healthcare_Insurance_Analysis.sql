USE healthcare_insurance;
##Question 1. How many total members are in the dataset?
##Verify the total number of enrollment records.
SELECT COUNT(*) AS Total_Members
FROM enrollment_records;
##Question 2. How many members are enrolled in each insurance plan?
##Business purpose: Identify the most and least common insurance plans.
SELECT
    Insurance_Plan,
    COUNT(*) AS Total_Members
FROM enrollment_records
GROUP BY Insurance_Plan
ORDER BY Total_Members DESC;
##Question 3. How many members are enrolled with each insurance carrier?Compare enrollment across insurance carriers.
SELECT Carrier, COUNT(*) AS Total_Members
FROM enrollment_records
GROUP BY Carrier
ORDER BY Total_Members DESC;

##Question 4. How many members are in each eligibility category? Understand the distribution of eligible, ineligible, pending, and unknown records.
SELECT
    Eligibility_Status,
    COUNT(*) AS Total_Members
FROM enrollment_records
GROUP BY Eligibility_Status
ORDER BY Total_Members DESC;
##Question 5. How many members have Active, Pending, or Terminated coverage? Understand members' current coverage status.
SELECT
    Coverage_Status,
    COUNT(*) AS Total_Members
FROM enrollment_records
GROUP BY Coverage_Status
ORDER BY Total_Members DESC;
##Section 2: Healthcare plan and carrier analysis
##Question 6. How many members are in each insurance plan by eligibility status? Compare eligibility across different insurance plans.
SELECT
    Insurance_Plan,
    Eligibility_Status,
    COUNT(*) AS Total_Members
FROM enrollment_records
GROUP BY
    Insurance_Plan,
    Eligibility_Status
ORDER BY
    Insurance_Plan,
    Total_Members DESC;
    ##Question 7. Which insurance carriers have the most eligible members?Compare eligible enrollment across carriers.
SELECT
    Carrier,
    COUNT(*) AS Eligible_Members
FROM enrollment_records
WHERE Eligibility_Status = 'Eligible'
GROUP BY Carrier
ORDER BY Eligible_Members DESC;
##Question 8. Which insurance plans have the most active coverage? Identify which plans have the highest active coverage enrollment.
SELECT
    Insurance_Plan,
    COUNT(*) AS Active_Members
FROM enrollment_records
WHERE Coverage_Status = 'Active'
GROUP BY Insurance_Plan
ORDER BY Active_Members DESC;
##Question 9. How many members are enrolled in each state? Understand geographic enrollment distribution.
SELECT
    State,
    COUNT(*) AS Total_Members
FROM enrollment_records
GROUP BY State
ORDER BY Total_Members DESC;
##Question 10. What is the age distribution of members? Understand the age groups represented in the dataset.
SELECT
    CASE
        WHEN Age < 18 THEN 'Under 18'
        WHEN Age BETWEEN 18 AND 29 THEN '18-29'
        WHEN Age BETWEEN 30 AND 44 THEN '30-44'
        WHEN Age BETWEEN 45 AND 59 THEN '45-59'
        WHEN Age >= 60 THEN '60+'
        ELSE 'Unknown'
    END AS Age_Group,
    COUNT(*) AS Total_Members
FROM enrollment_records
GROUP BY Age_Group
ORDER BY Total_Members DESC;
##Question 11. How many members are Male, Female, or Other?Understand the gender distribution in the dataset.
SELECT
    Gender,
    COUNT(*) AS Total_Members
FROM enrollment_records
GROUP BY Gender
ORDER BY Total_Members DESC;


##Question 12. What is the average age of members? Calculate the average age across records with a known age.
SELECT
    ROUND(AVG(Age), 2) AS Average_Age,
    MIN(Age) AS Minimum_Age,
    MAX(Age) AS Maximum_Age
FROM enrollment_records;


##Section 4: Financial analysis 
##What is the average monthly premium for each insurance plan? Compare average monthly premiums across plans.
SELECT
    Insurance_Plan,
    ROUND(AVG(Monthly_Premium), 2) AS Average_Premium
FROM enrollment_records
GROUP BY Insurance_Plan
ORDER BY Average_Premium DESC;


##Question 14. Which carriers have the highest average monthly premium? Compare average premium amounts across carriers.
SELECT
    Carrier,
    ROUND(AVG(Monthly_Premium), 2) AS Average_Premium
FROM enrollment_records
GROUP BY Carrier
ORDER BY Average_Premium DESC;


##Question 15. What are the highest, lowest, and average monthly premiums? Understand the overall premium range.
SELECT
    ROUND(MIN(Monthly_Premium), 2) AS Lowest_Premium,
    ROUND(MAX(Monthly_Premium), 2) AS Highest_Premium,
    ROUND(AVG(Monthly_Premium), 2) AS Average_Premium,
    ROUND(SUM(Monthly_Premium), 2) AS Total_Monthly_Premiums
FROM enrollment_records;


##Section 5: Data quality analysis
##These questions help demonstrate that you can identify missing or incomplete healthcare enrollment information.
##Question 16. How many records have an Unknown carrier?

SELECT COUNT(*) AS Unknown_Carrier_Count
FROM enrollment_records
WHERE Carrier = 'Unknown';


##Question 17. How many records have Unknown eligibility?
SELECT COUNT(*) AS Unknown_Eligibility_Count
FROM enrollment_records
WHERE Eligibility_Status = 'Unknown';


##Question 18. How many records have missing ages?
SELECT COUNT(*) AS Missing_Age_Count
FROM enrollment_records
WHERE Age IS NULL;


##Question 19. Which members have Unknown information? Identify records requiring additional review.
SELECT *
FROM enrollment_records
WHERE Carrier = 'Unknown'
   OR Eligibility_Status = 'Unknown'
   OR Enrollment_Date = 'Unknown';


##Question 20. Are there duplicate Member IDs? Identify records that may require duplicate-member investigation.
SELECT
    Member_ID,
    COUNT(*) AS Duplicate_Count
FROM enrollment_records
GROUP BY Member_ID
HAVING COUNT(*) > 1;