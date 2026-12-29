# E-commerce Data Pipeline

## Overview
An end-to-end Python pipeline that collects product information from the Web Scraper e-commerce demo site, cleans and analyses the records, then exports the results to CSV, Excel and SQLite.

## Pipeline
1. **Extract:** Requests and BeautifulSoup collect product details from the laptop, tablet and phone categories, following pagination where available.
2. **Transform:** Pandas standardises text, converts price/rating/review fields to numeric values, removes records missing essential fields, and deduplicates products by product URL.
3. **Analyse:** Summarises product counts by category, average price by category and average rating.
4. **Load:** Saves cleaned data to CSV and Excel and replaces the `products` table in a SQLite database.
5. **Logging:** Records pipeline progress, warnings and failures in `logs/pipeline.log`.

## Recorded run
The included execution log records a successful run that extracted and cleaned **141 product records**: 117 laptops, 21 tablets and 3 phones. This is a snapshot from the recorded run; live results may change as the demo website changes.

## Tools
Python, Requests, BeautifulSoup, Pandas, SQLite, logging, pathlib.

## Generated outputs

Running the pipeline creates `data/raw_products.csv`, `data/cleaned_products.csv`, `data/cleaned_products.xlsx` and `data/ecommerce_database.db`, plus `logs/pipeline.log`. These runtime outputs are generated locally and are not committed in this project folder.

## Run locally
```bash
python -m pip install -r requirements.txt
python ecommerce_pipeline.py
```

The script creates the `data/` and `logs/` directories if they do not exist. It requests the Web Scraper demo site at runtime, so an internet connection is required.

## Notes
This is a learning/portfolio project using a public demo e-commerce site, not a production data feed. Review the target site's terms and scraping guidance before adapting the code to another website.
