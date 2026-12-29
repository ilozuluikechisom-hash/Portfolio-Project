# Diabetes Patient Data Analysis

**Tools:** SQL Server / T-SQL

## Overview
Explores a diabetes patient dataset through data-quality checks, null handling, categorical summaries, readmission analysis and a summary view.

## Analysis techniques
- Null and distinct-value checks
- Conditional updates and type conversion
- Grouped patient summaries
- Readmission and insulin-use analysis
- CTE and `ROW_NUMBER()`
- View creation

## Source
[SQL script](../../../Diabetic%20Dataset.sql)

## Important execution warning
The script alters the source table, updates values and contains a CTE-based `DELETE` operation. Back up the data, verify the intended patient-level grain, and test on a copy before running any destructive statements.

## Data requirements
The script expects a `Diabetic_Data` table. Source data and database setup instructions are not included in this folder.

## Project status
Project documentation organised; original SQL script preserved at the repository root.
