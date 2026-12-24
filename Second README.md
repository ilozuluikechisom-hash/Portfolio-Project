<img width="548" height="318" alt="image" src="https://github.com/user-attachments/assets/7ce000fa-0241-4f6f-ac13-eb3e5c65a381" /> 
# Video Games Sales Analysis (EDA)

## Project Overview
This project explores video game sales data to identify patterns and trends across different platforms, genres, publishers, and regions. The analysis focuses on understanding how video game sales vary and which factors are associated with higher sales.

The project uses Exploratory Data Analysis (EDA) to clean, examine, and visualize the dataset, then draw insights from the findings.

## Objectives
- Explore global video game sales trends.
- Identify the platforms and genres with the highest sales.
- Examine sales performance across different regions.
- Identify publishers with strong sales performance.
- Understand how video game releases and sales have changed over time.
- Practice data cleaning, analysis, and visualization using Python.

## Tools and Technologies
- **Python** – data analysis
- **Pandas** – data manipulation and cleaning
- **NumPy** – numerical operations
- **Matplotlib** – data visualization
- **Seaborn** – statistical visualization
- **Jupyter Notebook** – analysis environment

## Project Workflow

### 1. Data Loading and Inspection
Loaded the dataset into a Pandas DataFrame and examined its structure, dimensions, column names, and data types.

### 2. Data Cleaning
Checked for missing values and duplicate records. Reviewed data quality issues and prepared the dataset for analysis.

### 3. Exploratory Data Analysis
Explored the dataset using summary statistics and visualizations to understand:
- Sales distribution
- Platform performance
- Genre performance
- Publisher performance
- Regional sales patterns
- Trends over time

### 4. Data Visualization
Used charts and plots to communicate patterns in the data and make comparisons across categories.

### 5. Insights and Findings
Summarized the major patterns observed during the analysis and considered what they reveal about video game sales.

## Key Areas Explored
- Global sales
- North American sales
- European sales
- Japanese sales
- Other regional sales
- Platform and genre comparisons
- Publisher performance
- Release-year trends

## Key Learnings
Through this project, I practised:
- Inspecting and understanding a real-world dataset.
- Identifying and handling missing values.
- Using Pandas for data manipulation.
- Performing exploratory analysis.
- Creating visualizations with Matplotlib and Seaborn.
- Interpreting charts and communicating findings.

## Conclusion
This project strengthened my understanding of the EDA process and gave me practical experience working with Python libraries for data analysis. It also helped me improve my ability to identify patterns, interpret visualizations, and communicate findings from a dataset.

## Repository Contents
- `Video Games Sales EDA.ipynb` – Jupyter Notebook containing the analysis and visualizations.
- `README.md` – Project documentation.
- Dataset – The dataset used for the analysis, if included.





# House Prices — Exploratory Data Analysis (EDA)

## Project Overview

This project focuses on performing Exploratory Data Analysis (EDA) on the House Prices dataset to understand the factors associated with residential property prices.

The analysis explores property characteristics, identifies patterns in selling prices, examines relationships between variables, and investigates unusual observations within the dataset.

## Project Objectives

The main objectives of this project are to:

- Understand the structure and characteristics of the dataset.
- Identify and handle missing values.
- Check for duplicate records and potential data quality issues.
- Explore the distribution of property prices and other variables.
- Investigate relationships between property characteristics and sale prices.
- Identify potential outliers.
- Create additional variables through feature engineering.

## Tools and Technologies

- **Python** — Data analysis and manipulation.
- **Pandas** — Data cleaning and manipulation.
- **NumPy** — Numerical operations.
- **Matplotlib** — Data visualization.
- **Seaborn** — Statistical data visualization.
- **Jupyter Notebook** — Analysis and documentation.

## Project Workflow

The analysis followed these stages:

1. Data loading and initial inspection.
2. Dataset exploration and summary statistics.
3. Missing value identification and treatment.
4. Duplicate record assessment.
5. Univariate analysis.
6. Bivariate analysis.
7. Outlier analysis.
8. Correlation analysis.
9. Feature engineering.
10. Interpretation of findings and conclusions.

## Key Findings

### 1. Sale Price Distribution
Most properties were concentrated within the $100,000–$200,000 selling price range, while relatively few properties were sold at higher prices.

### 2. Overall Quality
A quality rating of 5 was the most frequently occurring rating, followed by a rating of 6. This indicates that properties with moderate overall quality were more common in the dataset.

### 3. House Style
Single-storey properties (1Story) represented the most common house style, while styles such as 2.5Fin and 2.5Unf were less frequently represented.

### 4. Neighbourhood Distribution
NAmes had the highest number of property observations, while Blueste had the lowest.

### 5. Living Area and Sale Price
The analysis indicated a generally positive relationship between above-ground living area and sale price. Properties with larger living areas tended to record higher selling prices.

### 6. Overall Quality and Sale Price
Properties with higher overall quality ratings generally recorded higher selling prices, suggesting that property quality is an important characteristic associated with value.

### 7. Neighbourhood and Sale Price
Property prices varied across neighbourhoods. NoRidge recorded the highest average sale price at approximately $335,295, while MeadowV recorded the lowest at approximately $98,576.

### 8. Year Built and Sale Price
Newer properties generally tended to record higher selling prices than older properties, although prices varied across construction years.

### 9. Garage Capacity and Sale Price
Properties with greater garage capacity generally recorded higher selling prices, although the relationship was not strictly linear.

### 10. Correlation Analysis
OverallQual and GrLivArea showed relatively strong positive relationships with SalePrice. This suggests that overall property quality and living area are important variables to consider when examining property prices.

### 11. Outlier Analysis
Potential outliers were identified in SalePrice and GrLivArea. These observations may represent exceptional properties or possible data irregularities and should be investigated before removal.

## Feature Engineering

Four additional variables were created to provide further insight into property characteristics:

- `HouseAgeAtSale` — Age of the property at the time of sale.
- `YearsSinceRemodel` — Number of years since the property was remodelled.
- `TotalPorchArea` — Combined area of the different porch and deck features.
- `TotalBathrooms` — Combined bathroom count, accounting for full and half bathrooms.

## Conclusion

This project provided an opportunity to explore and understand the House Prices dataset through data cleaning, statistical analysis, visualization, and feature engineering.

The findings suggest that factors such as overall quality, living area, neighbourhood and garage capacity are associated with variations in property selling prices.

The project also highlighted the importance of proper missing value treatment, outlier investigation and careful interpretation of statistical relationships when working with real-world datasets.

## Repository Contents

- `House Price EDA.ipynb` — Jupyter Notebook containing the analysis, visualizations and interpretations.
- `README.md` — Project documentation and summary of findings.

---

*This project was completed as part of my practical learning journey in Python and Data Analytics.*

# Olist Brazilian E-Commerce: Exploratory Data Analysis

## Project Overview

This project explores the Olist Brazilian E-Commerce dataset to evaluate the performance of an online marketplace across sales, customer behaviour, payment preferences, delivery operations and customer satisfaction.

The analysis uses Python to investigate business questions, assess data quality, identify patterns and translate findings into insights that can support business decision-making.

## Business Objective

To evaluate Olist's marketplace performance by analysing sales, customer purchasing behaviour, delivery efficiency and customer satisfaction, and identify data-supported opportunities for improvement.

## Tools and Technologies

- **Python** – Data analysis
- **Pandas** – Data manipulation and analysis
- **NumPy** – Numerical operations
- **Matplotlib** – Data visualisation
- **Seaborn** – Statistical data visualisation
- **Jupyter Notebook** – Analysis environment

## Dataset

The project uses the Olist Brazilian E-Commerce dataset, which contains multiple interconnected datasets covering:

- Customers
- Orders
- Order items
- Payments
- Reviews
- Products
- Sellers
- Geolocation
- Product category translations

These datasets were examined and combined where necessary to answer the business questions.

## Project Workflow

The analysis followed these stages:

1. **Business Understanding** – Defined the project objective and key business questions.
2. **Data Inventory** – Examined the available datasets, columns, records and relationships.
3. **Data Quality Assessment** – Investigated missing values, duplicates, inconsistent timestamps, unusual numerical values and referential integrity.
4. **Data Cleaning and Preparation** – Prepared analysis-ready datasets while preserving original records and applying question-specific treatments.
5. **Exploratory Data Analysis** – Analysed sales, customers, payment methods, delivery performance and reviews.
6. **Statistical Analysis** – Examined numerical patterns and relationships between selected business variables.
7. **Business Insights** – Interpreted the findings in a business context.
8. **Recommendations and Conclusion** – Identified areas for further investigation and potential operational improvement.

## Business Questions

The project addressed the following questions:

1. How has Olist's monthly product sales value changed over time?
2. Which product categories generate the highest sales value?
3. Which payment methods do customers use most frequently?
4. How many unique customers have purchased through Olist?
5. What proportion of customers make repeat purchases?
6. Which customer states contribute the highest number of customers?
7. What is the average time between purchase and customer delivery?
8. What proportion of delivered orders arrive later than estimated?
9. Which customer states experience the longest delivery times?
10. How are customer review scores distributed?
11. Are late deliveries associated with lower review scores?
12. Which product categories receive the lowest average review scores?

## Key Findings

Some of the major findings from the analysis include:

- **Sales performance:** Product sales value increased substantially over the observed period, although monthly fluctuations were present.
- **Product categories:** Health & Beauty recorded the highest product sales value among the categories examined.
- **Payment preferences:** Credit cards were the most frequently used payment method.
- **Customer retention:** Approximately 3% of unique customers made repeat purchases within the observed period.
- **Customer distribution:** São Paulo accounted for approximately 41.92% of unique customers with delivered orders.
- **Delivery performance:** The average delivery time was approximately 12.62 days.
- **Late deliveries:** Approximately 8.19% of eligible delivered orders arrived later than estimated.
- **Customer satisfaction:** Five-star reviews were the most common, accounting for approximately 57.78% of review records.
- **Delivery and reviews:** Late deliveries were associated with substantially lower average review scores (2.56 compared with 4.29 for orders delivered on time or early).

## Data Quality Considerations

The data quality assessment identified several issues that required careful treatment:

- Missing values across selected datasets.
- Eight delivered orders without customer delivery dates.
- Six cancelled orders with delivery timestamps.
- 1,382 orders with timestamp-sequence inconsistencies.
- Zero-value payment and freight records.
- Products with missing category and other metadata fields.
- Multiple review records associated with some orders.
- One-to-many relationships across payment and order-item records.

Rather than automatically deleting unusual or incomplete records, treatment decisions were based on their relevance to each business question. Records with unreliable delivery sequences were excluded from calculations requiring verified delivery chronology.

## Important Limitations

- Product sales value represents the sum of product item prices and should not be interpreted as Olist's actual revenue or profit.
- The repeat-purchase rate reflects the observed dataset period and may not represent customers' long-term purchasing behaviour.
- The relationship between late deliveries and lower review scores indicates association, not causation.
- Some product categories have very small review samples, making their average scores less reliable.
- Delivery-time analysis is limited to eligible delivered orders with valid timestamps.

## Conclusion

This project provided an opportunity to examine how sales performance, customer purchasing behaviour, payment preferences, delivery operations and customer satisfaction relate to the overall performance of an e-commerce marketplace.

Beyond identifying numerical patterns, the analysis emphasised the importance of data quality, appropriate aggregation, careful interpretation and recognising the limitations of business conclusions.

The project strengthened my ability to approach datasets with business questions, conduct structured exploratory analysis and communicate findings in a meaningful way.

---

**Project Type:** Exploratory Data Analysis (EDA)  
**Domain:** E-Commerce / Business Analytics  
**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn

*This project was completed as part of my ongoing development in data analytics.*

# Superstore Business Performance Dashboard

## Project Overview

This project involves developing an interactive business dashboard using Python and Streamlit to analyze and visualize sales performance using the Sample Superstore dataset.

The dashboard provides an overview of key business performance indicators and allows users to explore sales and profit trends across different categories, regions, and customer segments.

## Project Objectives

- Analyze business sales and profit performance.
- Track important business KPIs.
- Explore sales trends over time.
- Compare performance across product categories and regions.
- Build an interactive dashboard for business reporting.
- Generate an Excel report from the analyzed data.

## Tools and Technologies

- **Python:** Main programming language.
- **Pandas:** Data cleaning, manipulation, and analysis.
- **Plotly:** Interactive data visualizations.
- **Streamlit:** Interactive dashboard development.
- **Excel:** Dataset storage and automated report output.

## Dataset

The project uses the Sample Superstore Excel dataset.

The dataset contains information relating to:
- Orders and shipping details.
- Customers and customer segments.
- Product categories and sub-categories.
- Sales, quantity, discounts, and profit.
- Geographic information, including regions, states, and cities.

The dashboard uses the Orders worksheet.

## Dashboard Features

### Key Performance Indicators (KPIs)

The dashboard displays four major business metrics:

- Total Sales
- Total Profit
- Total Orders
- Total Customers

### Interactive Filters

Users can explore the dataset using filters for:
- Region
- Product Category
- Order Date Range

### Data Visualizations

The dashboard includes visual analysis of:

- Sales by Category
- Profit by Region
- Sales by Segment
- Monthly Sales Trend
- Profit by Category

### Product Performance

A Top 10 Products by Sales summary provides an overview of the products generating the highest sales.

### Automated Reporting

The project includes an Excel reporting component designed to generate a business performance summary from the filtered dataset.

## Project Structure

```text
Superstore_Dashboard/
│
├── app.py
├── Sample - Superstore.xls
├── requirements.txt
├── Superstore_Automated_Report.xlsx
└── README.md
```

*Note: The automated report file is generated when the reporting component runs successfully.*

## Installation and Setup

### 1. Install Python

Ensure Python is installed on your computer.

### 2. Install the required libraries

Open Command Prompt in the project folder and run:

```bash
pip install -r requirements.txt
```

### 3. Run the dashboard

Run the following command:

```bash
streamlit run app.py
```

### 4. Open the dashboard

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

Open the URL in your web browser to interact with the dashboard.

## Skills Demonstrated

This project demonstrates practical application of:

- Python programming
- Data manipulation with Pandas
- Exploratory data analysis
- Data visualization
- KPI development
- Interactive dashboard development
- Excel reporting and automation

## Conclusion
The Superstore Business Performance Dashboard demonstrates how Python and business intelligence tools can be used to transform raw business data into meaningful visual insights.



# Healthcare Analytics Dashboard

An interactive healthcare analytics dashboard developed using **Python, Pandas, Plotly and Dash** to explore hospital admissions, patient demographics, medical conditions, billing patterns and healthcare-related metrics.

## Project Overview

This project focuses on analysing healthcare data through an interactive dashboard. It allows users to explore admission trends, patient demographics, medical conditions, billing information, insurance providers and test results using interactive visualisations and filters.

The project uses the Healthcare Dataset by Prasad Patil, sourced from Kaggle.

The original dataset contains 55,500 records and 15 columns.

## Technologies Used

- Python
- Pandas
- NumPy
- Plotly
- Dash
- Dash Bootstrap Components
- OpenPyXL

## Dashboard Features

The dashboard includes:

- **KPI Cards:** Total admissions, unique patients, average billing amount and average length of stay.
- **Interactive Filters:** Admission date, gender, medical condition and admission type.
- **Monthly Admission Trends:** Visualisation of admission patterns over time.
- **Admission Type Analysis:** Comparison of elective, emergency and urgent admissions.
- **Medical Condition Analysis:** Distribution of admissions across medical conditions.
- **Age Group Analysis:** Exploration of patient age categories.
- **Insurance Billing Analysis:** Comparison of billing amounts across insurance providers.
- **Test Results Analysis:** Distribution of normal, abnormal and inconclusive test results.
- **Hospital Analysis:** Comparison of admissions across hospitals.
- **Patient Records Table:** Interactive display of admission records.
- **Excel Report Download:** Export of dashboard data for further analysis.

## Data Cleaning and Quality Checks

Data quality checks were performed before updating the dashboard to use the cleaned dataset.

The following checks and actions were completed:

| Data Quality Check | Result |
|---|---|
| Original records | 55,500 |
| Original columns | 15 |
| Missing values | None detected |
| Exact duplicate rows | 534 |
| Duplicate rows removed | 534 |
| Cleaned records | 54,966 |
| Remaining exact duplicates | 0 |
| Negative billing records | 108 |
| Billing outliers using IQR | 0 |
| Invalid admission/discharge date order | 0 |

### Data Cleaning Decisions

- Exact duplicate records were removed using Pandas `drop_duplicates()`.
- The original dataset was preserved.
- A separate cleaned dataset, `healthcare_cleaned.csv`, was created.
- Negative billing values were retained because their meaning could not be established from the available dataset fields.
- Billing outliers were investigated using the Interquartile Range (IQR) method. No values were identified outside the calculated bounds.

## Dashboard Validation

The dashboard's main KPI calculations were independently checked against the cleaned dataset.

| KPI | Validated Result |
|---|---:|
| Total Admissions | 54,966 |
| Average Billing Amount | 25,544.31 |
| Average Length of Stay | 15.5 days |

The dashboard was also tested to confirm that:

- Filters update the dashboard.
- Charts respond to filter selections.
- The patient records table updates.
- Excel report downloads work.

## Project Structure

```text
Healthcare_Dash_Project/
│
├── app.py
├── assets/
│   └── style.css
│
├── billing_analysis.py
├── billing_investigation.py
├── billing_outliers.py
├── clean_data.py
├── data_quality.py
├── duplicate_analysis.py
├── validate_kpis.py
│
├── healthcare_dataset.csv
├── healthcare_cleaned.csv
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd Healthcare_Dash_Project
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the dashboard

```bash
python app.py
```

### 5. Open the dashboard

Visit the following address in your browser:

```text
http://127.0.0.1:8050/
```

## Dataset Source

**Healthcare Dataset – Prasad Patil**

[Kaggle Dataset](https://www.kaggle.com/datasets/prasad22/healthcare-dataset)

## Limitations

- The dataset is synthetic and does not represent actual patient records.
- Negative billing records remain in the cleaned dataset because their meaning could not be confirmed.
- The dashboard is intended for exploratory data analysis and portfolio demonstration, not clinical decision-making.

## Key Learning Outcomes

Through this project, I worked on:

- Data cleaning and preprocessing with Pandas.
- Data quality assessment and validation.
- Exploratory data analysis.
- KPI development and validation.
- Interactive dashboard development with Plotly Dash.
- Data visualisation and reporting.
- Exporting analytical data to Excel.


**Developed as part of my Data Analytics learning journey.**


# Global Development Insights Dashboard

## Project Overview

The **Global Development Insights Dashboard** is an interactive data analytics project built with Python, Streamlit, Pandas and Plotly.

The dashboard explores global development indicators across different continents and countries, focusing on population, economic growth (GDP per capita), and life expectancy.

It provides an interactive way to examine differences between continents, identify patterns and understand the relationship between economic performance and quality of life.

## Project Objectives

- Explore population distribution across continents.
- Compare average GDP per capita between continents.
- Examine life expectancy patterns across different regions.
- Investigate the relationship between GDP per capita and life expectancy.
- Track changes in life expectancy over time.
- Provide interactive filters for exploring specific continents and years.

## Key Dashboard Features

### 1. Global Overview (KPIs)
- Total number of countries.
- Total population.
- Average life expectancy.
- Average GDP per capita.

### 2. GDP per Capita by Continent
A bar chart comparing average GDP per capita across continents.

### 3. Life Expectancy Distribution
A box plot showing the distribution of life expectancy across continents.

### 4. GDP vs Life Expectancy
An interactive scatter plot exploring the relationship between economic wealth and life expectancy, with bubble sizes representing population.

### 5. Population Distribution
A pie chart illustrating each continent's share of the total population.

### 6. Life Expectancy Trends
A line chart showing how average life expectancy has changed across continents over time.

### 7. Country-Level Data
An interactive table displaying country-level indicators, with an option to download filtered results as a CSV file.

## Tools and Technologies

- **Python:** Data analysis and dashboard development.
- **Pandas:** Data manipulation and aggregation.
- **Streamlit:** Interactive dashboard development.
- **Plotly Express:** Data visualization.
- **Gapminder Dataset:** Source of the global development data.

## Dataset

The project uses the Gapminder dataset available through Plotly Express.

It contains information on:
- Country
- Continent
- Year
- Population
- Life expectancy
- GDP per capita

## Installation and Setup

1. Clone this repository:

   ```bash
   git clone YOUR_REPOSITORY_URL
   ```

2. Navigate into the project directory:

   ```bash
   cd global-development-insights
   ```

3. Install the required libraries:

   ```bash
   pip install streamlit pandas plotly
   ```

4. Run the dashboard:

   ```bash
   streamlit run app.py
   ```

## Key Takeaway

This project demonstrates how Python can be used to transform raw datasets into interactive visualizations that make global development indicators easier to explore and understand.

---

**Developed as part of my continuous learning journey in Data Analytics.**

# Quotes and Authors Web Scraper

## Project Overview

This project is a beginner-friendly web scraping project built with Python, Requests, Beautiful Soup, and Pandas.

The project extracts quotes, authors, and associated tags from [Quotes to Scrape](https://quotes.toscrape.com/), a website designed for practising web scraping.

The extracted information is collected across multiple pages, cleaned, organised into a structured dataset, and exported into different file formats.

## Project Objectives

- Understand how to retrieve webpage content using Python.
- Practise parsing HTML with Beautiful Soup.
- Extract quotes, authors, and tags from a website.
- Implement pagination to collect information across multiple pages.
- Clean and organise extracted data using Pandas.
- Export datasets into CSV, Excel, and JSON formats.

## Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | Programming language |
| Requests | Retrieving webpage content |
| Beautiful Soup | Parsing HTML and extracting data |
| Pandas | Data cleaning and organisation |
| Jupyter Notebook | Development environment |
| OpenPyXL | Writing Excel files |

## Website Analysed

**Website:** [Quotes to Scrape](https://quotes.toscrape.com/)

The website contains quotes from different authors, alongside tags describing each quote.

The following information was extracted:

- Quote: The actual quote text.
- Author: The name of the person attributed to the quote.
- Tags: Categories associated with each quote.

## Data Extraction Process

The scraping process involved the following steps:

1. Sending HTTP requests to retrieve webpage content using Requests.
2. Parsing the returned HTML using Beautiful Soup.
3. Identifying relevant HTML elements and attributes.
4. Extracting quote text, author names, and tags.
5. Implementing pagination to navigate through multiple pages.
6. Storing the extracted records in a Python list of dictionaries.

## Data Cleaning and Preparation

Pandas was used to transform the extracted records into a DataFrame.

The cleaning process included:

- Checking the dataset structure.
- Identifying missing values.
- Removing duplicate records.
- Removing records with missing quote text or author names.
- Resetting the DataFrame index.

## Data Analysis

Basic exploratory analysis was performed to understand the extracted dataset.

This included:

- Counting the total number of quotes.
- Identifying the number of unique authors.
- Finding authors with the highest number of quotes.

## Data Storage

The cleaned dataset was exported into three formats:

- `quotes.csv`
- `quotes.xlsx`
- `quotes.json`

These formats allow the extracted information to be used in different data analysis and reporting workflows.

## Project Files

```text
beautifulsoup-quotes-web-scraper/
│
├── Project_1_Quotes_Web_Scraper.ipynb
├── quotes.csv
├── quotes.xlsx
├── quotes.json
└── README.md
```

## Key Learning Outcomes

Through this project, I gained practical experience in:

- Retrieving data from websites using Python.
- Understanding and parsing HTML structures.
- Extracting structured information with Beautiful Soup.
- Handling pagination during web scraping.
- Cleaning and organising extracted data with Pandas.
- Exporting datasets into multiple file formats.

## Conclusion

This project provided an introduction to the practical application of web scraping in data analytics.

It demonstrated how information can be collected from publicly accessible websites, transformed into structured datasets, and prepared for further analysis.

This is my first project in my Beautiful Soup learning journey, and I look forward to applying these skills to more complex web scraping projects.




# Books to Scrape – Book Catalogue Web Scraper

## Project Overview

The **Books to Scrape – Book Catalogue Web Scraper** is a Python web scraping project that extracts book information from [Books to Scrape](https://books.toscrape.com/), a website designed for practising web scraping.

The project uses Python, Requests and BeautifulSoup to collect book information across multiple catalogue pages. Pandas is then used to organise and clean the extracted data before exporting it into different file formats.

A total of **1,000 books** were scraped from the website.

## Project Objectives

- Extract book information from a website using Python.
- Navigate through multiple catalogue pages using pagination.
- Collect structured data from HTML elements.
- Clean and transform extracted data.
- Store the collected information in a Pandas DataFrame.
- Export the final dataset into CSV, Excel and JSON formats.

## Tools and Technologies

- **Python:** Main programming language.
- **Requests:** Sends HTTP requests to retrieve webpage content.
- **BeautifulSoup:** Parses HTML and extracts book information.
- **Pandas:** Organises, cleans and transforms the scraped data.
- **Jupyter Notebook:** Development environment.

## Data Collected

The scraper extracts four main attributes for each book:

| Column | Description |
|---|---|
| Title | Full title of the book |
| Price | Listed book price |
| Availability | Stock availability displayed on the catalogue |
| Rating | Book rating converted into a numerical value |

## Project Workflow

1. **Website inspection:** Examined the website's HTML structure to identify the elements containing book information.
2. **Data extraction:** Used BeautifulSoup to extract book titles, prices, availability and ratings.
3. **Pagination:** Implemented navigation through the catalogue pages to collect records from the entire website.
4. **Data organisation:** Stored the extracted records in a Pandas DataFrame.
5. **Data cleaning:** Converted prices into numerical values and mapped rating descriptions to numerical scores.
6. **Data validation:** Checked the dataset for missing values and duplicate records.
7. **Data export:** Saved the dataset in CSV, Excel and JSON formats.

## Data Cleaning and Transformation

The following transformations were performed:

- Removed currency symbols from the price values and converted prices to numeric data types.
- Converted rating categories (One, Two, Three, Four and Five) into numerical values (1–5).
- Checked for missing values and duplicate records.

## Dataset Summary

| Metric | Result |
|---|---:|
| Total books scraped | 1,000 |
| Total columns | 4 |
| Missing values | 0 |
| Duplicate records | 0 |

## Exported Files

The dataset was exported into three formats:

- `books_catalogue.csv`
- `books_catalogue.xlsx`
- `books_catalogue.json`

## How to Run the Project

1. Clone or download this repository.
2. Install the required libraries:

```bash
pip install requests beautifulsoup4 pandas openpyxl
```

3. Open `Project_2_Book_Catalogue_Web_Scraper.ipynb` in Jupyter Notebook.
4. Run the notebook cells sequentially.
5. The extracted dataset can then be exported into the required formats.

## Key Learning Outcomes

Through this project, I gained practical experience in:

- Sending HTTP requests and retrieving webpage content.
- Inspecting and navigating HTML structures.
- Extracting information using BeautifulSoup.
- Implementing pagination in a web scraper.
- Working with dictionaries and lists to structure extracted data.
- Cleaning and transforming data with Pandas.
- Exporting structured datasets into multiple formats.

## Project Status

**Completed:** Multi-page catalogue scraping, extraction of 1,000 book records, data cleaning, validation and data export.

**Future Improvement:** Extend the scraper to visit individual product pages and extract additional book attributes.

---

**Author:** Chisom Ilozuluike  
**Project:** Python Web Scraping – Project 2


# Job Listings Web Scraper Using Python and BeautifulSoup

## Project Overview

The Job Listings Web Scraper is a Python-based web scraping project that extracts job information from [Fake Python Job Listings](https://realpython.github.io/fake-jobs/).

The project uses Requests and BeautifulSoup to collect job listing information from the website and retrieve detailed job descriptions from individual job pages.

The extracted information is organised into a structured dataset using Pandas and exported into CSV, JSON and Excel formats.

## Project Objectives

- Scrape job listings from a website using Python.
- Extract relevant information from individual job cards.
- Navigate individual job detail pages to retrieve complete descriptions.
- Practise handling multiple HTTP requests efficiently.
- Clean and organise scraped information into a structured DataFrame.
- Export the final dataset into multiple file formats.

## Tools and Technologies

- **Python:** Main programming language.
- **Requests:** Sends HTTP requests to retrieve website content.
- **BeautifulSoup:** Parses HTML and extracts relevant information.
- **Pandas:** Organises and manages the extracted data.
- **Concurrent.futures:** Handles multiple job description requests concurrently.
- **Jupyter Notebook:** Environment used to develop and execute the project.

## Dataset Description

The project successfully extracted 100 job listings containing six columns:

| Column | Description |
|---|---|
| Job Title | Title of the advertised position. |
| Company | Name of the hiring company. |
| Location | Location of the job. |
| Date Posted | Date the job was published. |
| Apply Link | URL of the individual job page. |
| Job Description | Detailed description of the advertised position. |

## Data Extraction Process

1. Sent an HTTP request to the job listings website using Requests.
2. Parsed the HTML content using BeautifulSoup.
3. Extracted job titles, company names, locations, posting dates and individual job links.
4. Visited individual job pages to retrieve job descriptions.
5. Used concurrent requests to retrieve multiple descriptions efficiently.
6. Organised the extracted information into a Pandas DataFrame.
7. Checked the dataset for missing values and duplicate records.
8. Exported the completed dataset into CSV, JSON and Excel formats.

## Project Results

The scraper successfully extracted:

- **100** job listings.
- **100** job descriptions.
- **6** structured dataset columns.
- **0** failed job description requests.

The final dataset was successfully exported into three formats.

## Output Files

- `job_listings.csv` – CSV version of the scraped dataset.
- `job_listings.json` – JSON version of the scraped dataset.
- `job_listings.xlsx` – Excel version of the scraped dataset.

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR-GITHUB-REPOSITORY-URL
```

### 2. Navigate to the project folder

```bash
cd YOUR-PROJECT-FOLDER
```

### 3. Install the required libraries

```bash
pip install requests beautifulsoup4 pandas openpyxl
```

### 4. Open Jupyter Notebook

```bash
jupyter notebook
```

### 5. Open the project notebook

Open `Project_3_Job_Listings_Web_Scraper.ipynb` and run the notebook cells in order.

The output files will be generated in the notebook's working directory.

## Key Learning Outcomes

Through this project, I gained practical experience in:

- Web scraping with Python and BeautifulSoup.
- Sending and managing HTTP requests.
- Extracting information from HTML elements.
- Scraping data across individual web pages.
- Using concurrent requests to improve extraction efficiency.
- Data organisation and cleaning with Pandas.
- Exporting structured datasets into CSV, JSON and Excel formats.

## Data Source

Website: [Fake Python Job Listings](https://realpython.github.io/fake-jobs/)

This website is designed for practising web scraping techniques.

---

**Project Category:** Web Scraping | Python | Data Extraction | Data Cleaning

**Author:** Chisom Ilozuluike

# Books to Scrape – Web Scraper Using Scrapy

## Project Overview

The Books to Scrape Web Scraper is a Python-based web scraping project developed using the Scrapy framework.

The project extracts book information from the [Books to Scrape](https://books.toscrape.com/) website, a practice website designed for learning web scraping techniques.

The scraper navigates through the website's catalogue pages, visits individual book pages and collects structured information about each book.

A total of 1,000 book records were extracted and exported into JSON, CSV and Excel formats.

## Project Objectives

- Build a web scraper using the Scrapy framework.
- Extract information from multiple catalogue pages.
- Implement pagination to navigate through the website.
- Follow individual book links to retrieve detailed information.
- Organise scraped information into a structured dataset.
- Export the extracted data into multiple file formats.

## Tools and Technologies

- **Python:** Main programming language.
- **Scrapy:** Web scraping and crawling framework.
- **Pandas:** Data organisation and export.
- **OpenPyXL:** Excel file generation.
- **Anaconda Prompt:** Python environment and project execution.

## Dataset Description

The scraper extracted 1,000 books containing six fields:

| Column | Description |
|---|---|
| Title | Name of the book. |
| Price | Listed price of the book. |
| Availability | Stock availability information. |
| Rating | Star rating assigned to the book. |
| Product URL | Link to the individual book page. |
| Description | Description of the book. |

## Web Scraping Process

1. Created a Scrapy project and generated a spider.
2. Configured the target website and starting URL.
3. Used CSS selectors to identify book listings on catalogue pages.
4. Extracted individual book URLs.
5. Followed individual book links to retrieve detailed information.
6. Implemented pagination to crawl additional catalogue pages.
7. Used Scrapy's item extraction workflow to collect the records.
8. Exported the scraped results into JSON, CSV and Excel formats.
9. Performed data quality checks on the resulting dataset.

## Project Results

The scraper successfully collected:

- **1,000** book records.
- **6** structured data fields.
- **50** catalogue pages crawled.
- JSON, CSV and Excel output files.

The final dataset was checked for missing values and duplicate records.

## Output Files

- `books.json` – JSON version of the scraped dataset.
- `books.csv` – CSV version of the scraped dataset.
- `books.xlsx` – Excel version of the scraped dataset.

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR-GITHUB-REPOSITORY-URL
```

### 2. Navigate to the project directory

```bash
cd books_scraper
```

### 3. Install the required libraries

```bash
pip install scrapy pandas openpyxl
```

### 4. Run the spider

```bash
scrapy crawl books -O books.json
```

### 5. Export to CSV and Excel

```bash
python -c "import pandas as pd; df=pd.read_json('books.json'); df.to_csv('books.csv',index=False); df.to_excel('books.xlsx',index=False)"
```

## Key Learning Outcomes

Through this project, I gained practical experience in:

- Building web spiders with Scrapy.
- Extracting structured information using CSS selectors.
- Implementing pagination.
- Following links between catalogue and individual product pages.
- Understanding Scrapy requests, responses and callbacks.
- Exporting scraped data into JSON, CSV and Excel formats.
- Performing basic data quality checks.

## Data Source

[Books to Scrape](https://books.toscrape.com/)

This website is intended for practising web scraping techniques.

---

**Project Category:** Web Scraping | Python | Scrapy | Data Extraction

**Author:** Chisom Ilozuluike


# Quotes and Authors Web Scraper Using Scrapy

## Project Overview

The Quotes and Authors Web Scraper is a Python-based web scraping project built using the Scrapy framework.

The project extracts quotes, author names and associated tags from [Quotes to Scrape](https://quotes.toscrape.com/), a website designed for practising web scraping techniques.

The spider navigates through multiple pages, collects structured information and exports the scraped results into JSON and CSV formats.

A total of **100 quotes across 10 pages** were successfully extracted.

## Project Objectives

- Build a web scraper using the Scrapy framework.
- Extract quotes, authors and associated tags from a website.
- Implement pagination to navigate multiple pages.
- Understand Scrapy spiders, requests, responses and CSS selectors.
- Export scraped data into JSON and CSV formats.

## Tools and Technologies

- **Python:** Main programming language.
- **Scrapy:** Framework used for web scraping and crawling.
- **CSS Selectors:** Used to locate and extract HTML elements.
- **JSON:** Used to store structured scraped data.
- **CSV:** Used to store tabular scraped data.
- **Anaconda Prompt:** Used to manage the Python environment and execute the project.

## Dataset Description

The scraper extracted 100 records containing three main fields:

| Column | Description |
|---|---|
| Quote | The text of each quote. |
| Author | The name of the person associated with the quote. |
| Tags | Tags associated with each quote. |

## Web Scraping Process

1. Created a Scrapy project using the Scrapy command-line interface.
2. Generated a spider to crawl the target website.
3. Configured the starting URL and allowed domain.
4. Used CSS selectors to identify quote containers and extract quote text, author names and tags.
5. Implemented pagination using the website's Next Page link.
6. Used Scrapy's `response.follow()` method to navigate between pages.
7. Used `yield` to return extracted records to Scrapy.
8. Exported the scraped results into JSON and CSV files.

## Project Results

The scraper successfully extracted:

- **100** quotes.
- **10** catalogue pages.
- Author names associated with each quote.
- Tags associated with each quote.

The extracted data was successfully exported into two formats.

## Output Files

- `quotes.json` – JSON version of the scraped dataset.
- `quotes.csv` – CSV version of the scraped dataset.

## Project Structure

```text
quotes_scraper/
│
├── scrapy.cfg
├── quotes.json
├── quotes.csv
│
└── quotes_scraper/
    ├── __init__.py
    ├── items.py
    ├── middlewares.py
    ├── pipelines.py
    ├── settings.py
    │
    └── spiders/
        ├── __init__.py
        └── quotes.py
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR-GITHUB-REPOSITORY-URL
```

### 2. Navigate to the project directory

```bash
cd quotes_scraper
```

### 3. Install Scrapy

```bash
pip install scrapy
```

### 4. Run the spider and export to JSON

```bash
scrapy crawl quotes -O quotes.json
```

### 5. Export to CSV

```bash
scrapy crawl quotes -O quotes.csv
```

**Note:** The `-O` option overwrites an existing output file, while `-o` appends to an existing file.

## Key Learning Outcomes

Through this project, I gained practical experience in:

- Building web spiders using Scrapy.
- Extracting structured information using CSS selectors.
- Understanding Scrapy requests and responses.
- Implementing pagination to crawl multiple website pages.
- Extracting multiple values, including tags, using `getall()`.
- Exporting scraped data into JSON and CSV formats.
- Organising web scraping projects using a structured Python framework.

## Data Source

[Quotes to Scrape](https://quotes.toscrape.com/)

This website is designed for practising web scraping techniques.

---

**Project Category:** Web Scraping | Python | Scrapy | Data Extraction

**Author:** Chisom Ilozuluike

# E-commerce Laptop Scraper Using Selenium

## Project Overview

This project is a web scraping solution built with Python and Selenium to extract laptop product information from the Web Scraper Test E-commerce website.

The project demonstrates how Selenium can automate browser interactions, navigate through multiple product pages, and extract information from dynamically loaded web content.

## Project Objectives

- Automate browser interactions using Selenium.
- Navigate through multiple product listing pages.
- Extract product information from website HTML elements.
- Handle pagination automatically.
- Clean and organize extracted data.
- Export scraped data into different file formats.

## Technologies Used

- Python
- Selenium
- Pandas
- Chrome WebDriver

## Website

[Web Scraper Test – E-commerce Laptops](https://www.webscraper.io/test-sites/e-commerce/ajax/computers/laptops)

## Data Extracted

The scraper collected the following information:

- Product Name
- Price
- Description
- Reviews
- Rating
- Product URL
- Website Category

## Key Features

1. **Browser Automation:** Used Selenium WebDriver to launch and control Google Chrome.
2. **Dynamic Content Extraction:** Retrieved product information from dynamically loaded website content.
3. **Pagination:** Automated navigation through 20 product listing pages.
4. **Data Cleaning:** Checked for missing values and duplicate records.
5. **Rating Extraction:** Extracted product ratings by counting star-rating HTML elements.
6. **Data Export:** Saved the collected dataset in CSV, JSON, and Excel formats.

## Project Results

- Total products scraped: 117
- Total pages processed: 20
- Missing values: 0
- Duplicate records: 0
- Unique products: 117

## Key Learning Outcomes

- Understanding Selenium WebDriver.
- Locating HTML elements using Selenium.
- Automating pagination and browser interactions.
- Extracting information from dynamic websites.
- Cleaning and validating scraped datasets.
- Exporting structured data using Pandas.

## Conclusion

This project strengthened my understanding of browser automation and dynamic web scraping, particularly the use of Selenium to interact with websites that require browser-based navigation.

**Author:** Ilozuluike Chisom Stephanie


# Infinite Scroll Web Scraper Using Selenium

## Project Overview

This project explores automated web scraping from an infinite-scroll webpage using Python and Selenium.

Unlike traditional websites with numbered pagination, infinite-scroll websites dynamically load additional content as users scroll down the page.

The project demonstrates how Selenium can simulate scrolling, detect dynamically loaded content, extract information, and organize the results into structured datasets.

## Project Objectives

- Understand how infinite scrolling works.
- Automate webpage scrolling using Selenium.
- Identify and locate dynamic HTML elements.
- Extract timestamps and corresponding text content.
- Prevent duplicate records.
- Structure and export scraped data.

## Website

[ExpandTesting – Infinite Scroll](https://practice.expandtesting.com/infinite-scroll)

## Technologies Used

- Python
- Selenium
- Pandas
- Chrome WebDriver
- Regular Expressions

## Data Extracted

The scraper collects:

- Timestamp
- Generated Text Content

## Key Features

1. **Browser Automation:** Opens and controls Google Chrome using Selenium WebDriver.
2. **HTML Inspection:** Identifies the content container and individual content blocks.
3. **Automated Scrolling:** Uses JavaScript execution through Selenium to scroll to the bottom of the webpage.
4. **Dynamic Content Loading:** Allows time for additional content to load after scrolling.
5. **Data Extraction:** Retrieves timestamps and their corresponding text paragraphs.
6. **Duplicate Prevention:** Uses a Python set to prevent repeated timestamps from being stored.
7. **Data Structuring:** Converts extracted records into a Pandas DataFrame.
8. **Data Export:** Exports the resulting dataset into CSV and Excel formats.

## Project Workflow

1. Launch the browser.
2. Navigate to the infinite-scroll webpage.
3. Inspect the HTML structure.
4. Locate the content container.
5. Extract the available content.
6. Scroll automatically to trigger additional content loading.
7. Repeat extraction while checking for duplicate records.
8. Convert the collected records into a DataFrame.
9. Export the dataset.

## Key Learning Outcomes

- Understanding infinite-scroll websites.
- Using Selenium to execute JavaScript.
- Automating scrolling and browser interactions.
- Locating nested HTML elements.
- Extracting dynamically generated content.
- Using regular expressions to extract timestamps.
- Managing duplicate records.
- Using Pandas to structure and export data.

## Conclusion

This project provided practical experience with infinite-scroll scraping and demonstrated how browser automation can be used to extract information from websites that dynamically load content as users interact with them.

**Author:** Ilozuluike Chisom Stephanie


# Global Healthcare Indicators Analysis

## Project Overview

The **Global Healthcare Indicators Analysis** is a data analytics project that explores the relationship between life expectancy and current health expenditure across four African countries: Nigeria, Ghana, Kenya, and South Africa.

The project uses data retrieved from the **World Bank API** and analyzes trends from 2015 to 2024 using Python.

## Project Objectives

- Retrieve healthcare indicators from the World Bank API.
- Analyze life expectancy trends across selected African countries.
- Examine current health expenditure as a percentage of GDP.
- Compare healthcare indicators across countries.
- Explore the relationship between healthcare expenditure and life expectancy.
- Export cleaned and combined datasets for further analysis.

## Countries Covered

| Country | Country Code |
|---|---|
| Nigeria | NGA |
| Ghana | GHA |
| Kenya | KEN |
| South Africa | ZAF |

## Indicators Analyzed

1. **Life expectancy at birth (years)**  
   World Bank Indicator Code: `SP.DYN.LE00.IN`

2. **Current health expenditure (% of GDP)**  
   World Bank Indicator Code: `SH.XPD.CHEX.GD.ZS`

## Tools and Technologies

- Python
- Requests
- Pandas
- Matplotlib
- Microsoft Excel
- Postman
- World Bank API

## Methodology

1. Used Postman to test the World Bank API endpoints.
2. Retrieved indicator data programmatically using Python Requests.
3. Converted the API responses into Pandas DataFrames.
4. Cleaned and organized the datasets.
5. Merged the life expectancy and health expenditure datasets using country and year.
6. Performed descriptive analysis and correlation analysis.
7. Created visualizations using Matplotlib.
8. Exported the final combined dataset to CSV and Excel.

## Key Findings

- South Africa recorded the highest average life expectancy among the four countries during the period analyzed, at approximately 65.11 years.
- Nigeria recorded the lowest average life expectancy, at approximately 53.19 years.
- South Africa had the highest average current health expenditure as a percentage of GDP among the four countries, at approximately 8.42%.
- Nigeria's average current health expenditure was approximately 3.66% of GDP.
- The correlation coefficient between life expectancy and current health expenditure was approximately **0.4543**, indicating a moderate positive relationship in the available observations.

These findings describe associations in the dataset and do not establish that healthcare expenditure directly causes changes in life expectancy.

## Data Limitations

The World Bank API returned missing values for current health expenditure for all four countries in 2024.

These values were retained as missing rather than replaced with zero. Consequently, the correlation analysis used the 36 available observations from 2015 to 2023.

## Project Files

- `healthcare_api_analysis.py` – Python script used to retrieve, process, analyze, and visualize the data.
- `healthcare_data.csv` – Exported life expectancy dataset.
- `healthcare_data.xlsx` – Excel version of the life expectancy dataset.
- `global_healthcare_indicators.csv` – Final combined dataset in CSV format.
- `global_healthcare_indicators.xlsx` – Final combined dataset in Excel format.
- `life_expectancy_comparison.png` – Life expectancy comparison visualization.
- `health_expenditure_vs_life_expectancy.png` – Scatter plot showing the relationship between healthcare expenditure and life expectancy.

## Data Source

World Bank Open Data API: https://api.worldbank.org/

## How to Run the Project

1. Clone or download this repository.
2. Install the required Python libraries:

   ```bash
   pip install requests pandas matplotlib openpyxl
   ```

3. Open the project directory.
4. Run the Python script:

   ```bash
   python healthcare_api_analysis.py
   ```

## Conclusion

This project demonstrates how public health data can be retrieved through APIs, processed using Python, and analyzed to identify patterns across countries.

It also highlights the importance of data availability and careful interpretation when examining relationships between healthcare spending and population health outcomes.




# Pharmaceutical Data Analysis Using the openFDA API

## Project Overview

The **Pharmaceutical Data Analysis Project** is a data analytics project that retrieves pharmaceutical product information from the US Food and Drug Administration's (FDA) openFDA Drug National Drug Code (NDC) API.

The project uses Python to collect, clean, process, analyze, and visualize pharmaceutical product records. It explores product classifications, dosage forms, pharmaceutical labelers, routes of administration, and marketing categories.

A sample of 100 pharmaceutical product records was retrieved through the API and analyzed using Python.

## Project Objectives

- Retrieve pharmaceutical product records through a REST API.
- Understand and process JSON API responses.
- Clean and prepare pharmaceutical data for analysis.
- Examine pharmaceutical product type distributions.
- Identify commonly listed dosage forms.
- Explore pharmaceutical labelers and routes of administration.
- Analyze marketing categories.
- Create visualizations to communicate findings.
- Export processed datasets for further analysis.

## Tools and Technologies

- **Python:** Main programming language.
- **Requests:** API data retrieval.
- **Pandas:** Data manipulation and analysis.
- **Matplotlib:** Data visualization.
- **Postman:** API endpoint testing.
- **Jupyter/Anaconda Environment:** Python development environment.
- **Excel and CSV:** Data storage and export formats.

## Data Source

**API:** openFDA Drug NDC API

**Endpoint:** https://api.fda.gov/drug/ndc.json?limit=100

The API provides information from the FDA's National Drug Code Directory, including product names, labelers, dosage forms, routes, and marketing information.

The dataset used in this project contains 100 retrieved records.

**Important:** NDC Directory inclusion or assignment does not mean that a product is FDA-approved. The dataset represents US drug listing information and does not establish registration or authorization for sale in Nigeria.

## Project Methodology

### 1. API Data Retrieval

- Connected to the openFDA Drug NDC API using Python Requests.
- Tested the API endpoint using Postman.
- Retrieved 100 pharmaceutical product records.
- Converted the JSON response into a Pandas DataFrame.

### 2. Data Exploration

Examined the dataset's structure, column names, data types, and missing values.

The original dataset contained 22 columns, including:

- Product NDC
- Generic name
- Brand name
- Labeler name
- Active ingredients
- Dosage form
- Route
- Product type
- Marketing category
- Marketing start date
- Marketing end date

### 3. Data Cleaning

Selected 10 relevant columns for the analysis.

Handled missing values in the brand name, route, and marketing end date columns by replacing them with "Not specified".

The resulting analysis dataset contained:

- 100 records
- 10 selected columns
- 0 missing values in the selected columns

The original retrieved dataset was preserved.

### 4. Data Analysis

The project explored the following areas:

- Pharmaceutical product type distribution.
- Dosage form distribution.
- Top 10 pharmaceutical labelers.
- Route of administration distribution.
- Marketing category distribution.

### 5. Data Visualization

Matplotlib was used to create charts illustrating:

- Pharmaceutical product type distribution.
- Top 10 dosage forms.
- Top 10 pharmaceutical labelers.
- Route of administration distribution.

### 6. Data Export

The cleaned dataset and analysis results were exported into CSV and Excel formats for further use.

## Key Findings

The product type analysis produced the following distribution:

| Product Type | Number of Records | Percentage |
|---|---:|---:|
| Human OTC Drug | 73 | 73% |
| Human Prescription Drug | 18 | 18% |
| Drug for Further Processing | 5 | 5% |
| Bulk Ingredient | 3 | 3% |
| Plasma Derivative | 1 | 1% |
| **Total** | **100** | **100%** |

**Key observation:** Human OTC drugs represented the largest category, accounting for 73% of the retrieved records, followed by human prescription drugs at 18%.

These findings describe the retrieved sample only and should not be generalized to the entire pharmaceutical market.

## Project Files

| File | Description |
|---|---|
| `pharmaceutical_data_analysis.py` | Main Python analysis script |
| `pharmaceutical_products_cleaned.csv` | Cleaned pharmaceutical dataset |
| `pharmaceutical_products_cleaned.xlsx` | Cleaned dataset in Excel format |
| `product_type_distribution.csv` | Product type analysis |
| `dosage_form_distribution.csv` | Dosage form analysis |
| `top_10_labelers.csv` | Top labelers analysis |
| `route_distribution.csv` | Route distribution analysis |
| `marketing_category_distribution.csv` | Marketing category analysis |
| `product_type_distribution.png` | Product type visualization |
| `dosage_form_distribution.png` | Dosage form visualization |
| `top_10_labelers.png` | Labeler visualization |
| `route_distribution.png` | Route visualization |

## How to Run the Project

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd pharmaceutical_data_analysis
```

### 3. Install Required Libraries

```bash
pip install requests pandas matplotlib openpyxl
```

### 4. Run the Python Script

```bash
python pharmaceutical_data_analysis.py
```

The script retrieves the API data, performs the analysis, exports the datasets, and generates visualizations.

## Limitations

- The analysis is based on a sample of 100 API records.
- Findings may differ when retrieving a larger or different sample.
- Some API fields contain missing values.
- Missing information was retained as "Not specified" rather than treated as confirmed product characteristics.
- The dataset represents US FDA NDC Directory listing information, not Nigerian pharmaceutical registration data.
- The project does not evaluate drug effectiveness, safety, or clinical outcomes.

## Conclusion

This project demonstrates how API integration can support pharmaceutical data exploration and analysis.

By combining Python Requests, Pandas, and Matplotlib, pharmaceutical product information was retrieved, cleaned, analyzed, visualized, and exported into reusable formats.

The project strengthened practical skills in API integration, JSON processing, data cleaning, exploratory data analysis, and data visualization.

---

**Project Category:** API Data Analytics / Pharmaceutical Data Analysis  
**Data Source:** US FDA openFDA Drug NDC API  
**Tools:** Python, Requests, Pandas, Matplotlib, Postman, Excel

# End-to-End E-Commerce Data Pipeline Using Python

## Project Overview

The E-Commerce Data Pipeline is a Python-based data engineering project designed to demonstrate how product information can be collected from an e-commerce website, cleaned, transformed, analyzed, and stored in different formats.

The project implements an Extract, Transform, and Load (ETL) workflow, combining web scraping techniques with data processing and database storage.

The objective is to simulate a practical data pipeline that transforms raw website information into structured datasets suitable for further analysis.

## Project Objectives

- Extract product information from an e-commerce website.
- Understand HTML parsing and web scraping using Python.
- Clean and transform raw product records using Pandas.
- Handle missing values, duplicates, and inconsistent data types.
- Perform basic exploratory analysis on the extracted products.
- Store processed data in CSV, Excel, and SQLite formats.
- Implement logging to monitor pipeline execution.
- Explore opportunities for automating recurring pipeline runs.

## Tools and Technologies

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Requests | Retrieving webpage content |
| BeautifulSoup | Parsing HTML and extracting product information |
| Pandas | Data cleaning, transformation, and analysis |
| SQLite | Relational database storage |
| Openpyxl | Excel file generation |
| Logging | Recording pipeline activities |
| Anaconda Prompt | Python environment and execution |

## Data Source

Website: https://webscraper.io/test-sites/e-commerce/allinone

The project uses the Web Scraper e-commerce demonstration website as its data source.

Product information targeted for extraction includes:

- Product name
- Price
- Description
- Rating
- Number of reviews
- Product category
- Product URL
- Scraping timestamp

## Project Workflow

### 1. Data Extraction

The extraction stage retrieves product information from the selected e-commerce website.

Python Requests is used to send HTTP requests and retrieve webpage HTML.

BeautifulSoup is then used to parse the HTML structure and locate product information through HTML elements and CSS selectors.

The extracted records are organized into a Pandas DataFrame and exported as a raw CSV file.

### 2. Data Cleaning and Transformation

The raw dataset is processed using Pandas.

The cleaning operations include:

- Removing unnecessary spaces from text fields.
- Converting product prices into numeric values.
- Converting ratings into numeric values.
- Extracting numerical review counts.
- Handling missing optional values.
- Removing records with missing essential information.
- Identifying and removing duplicate product URLs.
- Resetting the DataFrame index after cleaning.

The objective is to produce a consistent and structured dataset for analysis and storage.

### 3. Data Analysis

Basic exploratory analysis is performed to understand the extracted product information.

The analysis includes:

- Total number of products collected.
- Product distribution by category.
- Average product price by category.
- Average product rating.

These summaries provide an initial understanding of the collected e-commerce data.

### 4. Data Storage

The cleaned dataset is stored in multiple formats.

CSV: Provides a portable format for data exchange and further analysis.

Excel: Allows users to inspect and review the processed dataset in spreadsheet software.

SQLite: Stores the structured product records in a relational database for querying and future analysis.

### 5. Logging and Pipeline Execution

Python logging is used to record important pipeline activities, including extraction progress, cleaning completion, storage operations, and errors.

The pipeline is executed through a central function that coordinates the extraction, transformation, analysis, and loading stages.

Recurring execution can be scheduled using Windows Task Scheduler as an additional automation step.

## Project Structure

```text
ecommerce_data_pipeline/
│
├── ecommerce_pipeline.py
│
├── data/
│   ├── raw_products.csv
│   ├── cleaned_products.csv
│   ├── cleaned_products.xlsx
│   └── ecommerce_database.db
│
└── logs/
    └── pipeline.log
```

## Installation and Setup

Clone the repository:

```bash
(https://github.com/ilozuluikechisom-hash/Portfolio-Project)
```

Navigate into the project directory:

```bash
cd ecommerce_data_pipeline
```

Install the required libraries:

```bash
pip install requests beautifulsoup4 pandas openpyxl
```

Run the pipeline:

```bash
python ecommerce_pipeline.py
```

## Expected Outputs

After successful execution, the pipeline generates:

- Raw product dataset in CSV format.
- Cleaned product dataset in CSV format.
- Cleaned product dataset in Excel format.
- SQLite database containing the cleaned product records.
- Execution log documenting pipeline activities.

## Key Learning Outcomes

Through this project, I strengthened my practical understanding of:

- Web scraping and HTML parsing.
- HTTP requests and webpage retrieval.
- Data extraction from multiple product categories.
- Data cleaning and transformation with Pandas.
- Handling missing values and duplicate records.
- Basic exploratory data analysis.
- Relational database storage using SQLite.
- Logging and error handling in Python.
- ETL pipeline design and execution.

## Limitations and Future Improvements

The project uses a demonstration e-commerce website, so the extracted information is limited to the available website content.

The scraping process depends on the website's HTML structure. Changes to its layout may require adjustments to the CSS selectors.

Possible future improvements include:

- Adding more product categories and data sources.
- Implementing more robust pagination handling.
- Introducing automated data validation.
- Preserving historical product prices across pipeline runs.
- Implementing scheduled automation.
- Developing a dashboard to monitor product information and price trends.
- Expanding storage capabilities using PostgreSQL or another database system.

## Conclusion

This project demonstrates how web scraping, data cleaning, transformation, analysis, and storage can be combined into a single data pipeline.

It provided practical experience in building an ETL workflow with Python and understanding how raw information collected from websites can be transformed into structured data for further analysis.

**Tools:** Python | Requests | BeautifulSoup | Pandas | SQLite | CSV | Excel
