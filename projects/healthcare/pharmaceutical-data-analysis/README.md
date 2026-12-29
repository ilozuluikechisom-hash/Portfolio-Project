# Pharmaceutical Data Analysis

## Overview
A Python data analysis project that retrieves a 100-record sample from the openFDA National Drug Code (NDC) API, explores the returned fields, selects and cleans ten product attributes, and produces categorical summaries and charts.

## Analysis workflow
1. **Retrieve:** Sends a request to the openFDA NDC endpoint with a limit of 100 records.
2. **Explore:** Reviews the first records, columns, data types and missing-value counts.
3. **Clean:** Selects product NDC, generic and brand names, labeler, dosage form, route, product type, marketing category and marketing dates. Selected categorical fields are filled with `Not specified`.
4. **Export:** Writes the cleaned data to CSV and Excel.
5. **Analyse:** Calculates distributions for product type, dosage form, labeler, route and marketing category.
6. **Visualise:** Creates bar charts for product type, the ten most common dosage forms, the ten most frequently listed labelers and the ten most common routes.

## Dataset snapshot
The supplied cleaned dataset contains **100 records and 10 columns**. In this snapshot, 73 records are classified as human OTC drugs and 18 as human prescription drugs. These are counts from the supplied API sample, not a complete census of pharmaceutical products.

## Tools
Python, Requests, Pandas, Matplotlib, openFDA NDC API.

## Run locally
```bash
python -m pip install -r requirements.txt
python pharmaceutical_data_analysis.py
```

The script requires an internet connection to query openFDA. It writes CSV, Excel and PNG outputs to the current working directory.

## Interpretation notes
- The API request uses `limit=100`; results represent a limited sample.
- The analysis describes fields returned by the NDC API. It does not assess medicine safety, efficacy, prescribing suitability or clinical outcomes.
- The script fills missing values in selected categorical fields only; other fields may still contain missing values.
