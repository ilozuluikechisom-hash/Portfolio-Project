 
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
