# SQL Analysis Projects

This guide explains the SQL scripts currently included in the portfolio, the techniques visible in the scripts, and important execution considerations.

## 1. COVID-19 Data Exploration

**File:** [alex first portfolio project.sql](../alex%20first%20portfolio%20project.sql)  
**Platform indicated by the script:** SQL Server / T-SQL  
**Data tables referenced:** `CovidDeaths`, `CovidVaccinations`

### Analysis covered

- Selects and reviews COVID-19 case, death and population fields.
- Calculates death percentages and infection rates for Nigeria.
- Compares maximum infection levels across locations.
- Aggregates death counts by location and continent.
- Joins deaths and vaccination records by location and date.
- Uses a common table expression (CTE), a temporary table and a view to explore cumulative vaccinations.

### SQL concepts demonstrated

- Filtering, sorting and aggregation
- `GROUP BY` and aggregate functions
- Joins
- Type conversion with `CAST` and `CONVERT`
- Window functions and cumulative sums
- Common table expressions
- Temporary tables
- Views

### Before running

The script expects the two source tables to exist in the active SQL Server database. Review the vaccination-analysis statements before execution: the committed script contains query sections that may need syntax and aggregation corrections in the target database. Run it against a test copy of the data first.

## 2. Diabetes Patient Data Analysis

**File:** [Diabetic Dataset.sql](../Diabetic%20Dataset.sql)  
**Platform indicated by the script:** SQL Server / T-SQL  
**Source table referenced:** `Diabetic_Data`

### Analysis covered

- Checks the total number of records and null values across selected fields.
- Reviews distinct values in categorical columns.
- Converts question-mark placeholders to SQL `NULL` values.
- Summarises patient counts by gender, race and age group.
- Calculates average hospital stay and medication counts.
- Examines readmission categories and insulin-use patterns.
- Compares readmission outcomes with lab procedures.
- Creates a `diabetes_summary` view for downstream analysis.

### SQL concepts demonstrated

- Data-quality checks
- Null handling and conditional updates
- `CASE` expressions
- Grouping and aggregation
- Type conversion
- Common table expressions
- `ROW_NUMBER()` window function
- View creation

### Important data-safety note

The script includes a CTE followed by a `DELETE` statement to remove rows after assigning row numbers by `patient_nbr`. This permanently changes the source table when executed. Do not run that section on the only copy of a dataset. First make a backup, confirm that one row per patient is the intended analysis grain, and validate the deletion logic on a copy.

The script also alters column definitions and updates source values. Review those statements and confirm the table schema and database permissions before running the full script.

## Reproducibility notes

These scripts reference database tables rather than including database setup and source-data loading instructions. To make either project fully reproducible, add the source-data link, import steps, database/schema details, and verified execution results. Do not publish private or restricted patient-level data.

---

*Documentation reflects the SQL statements currently present in the repository; it does not claim that every statement has been executed successfully in a clean environment.*
