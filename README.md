Business Data Intelligence & Quality Pipeline

AdventureWorks Sales Data Analysis (2020–2022)

1. Project Overview

This project builds a data cleaning, validation, and analytics pipeline using the AdventureWorks retail sales dataset.

The objective is to transform raw business data into structured, analysis-ready datasets, store them in a DuckDB database, and generate meaningful business insights using SQL and Python.

The project focuses on data quality, sales performance, product analysis, territory analysis, and product return patterns.

2. Problem Statement

Raw business datasets may contain missing values, duplicate records, inconsistent formats, and data quality issues that affect analysis.

This project addresses these challenges by:

Profiling raw datasets to identify data quality issues.

Cleaning and standardizing sales, customer, product, and lookup data.

Validating the cleaned datasets.

Integrating the data into a DuckDB database.

Performing SQL-based business analysis.

Exporting reports and visualizing key findings.

3. Dataset Description

The project uses the AdventureWorks retail dataset, covering sales records from January 2020 to June 2022.

The datasets include:

Sales data (2020, 2021, and 2022)

Customer information

Product information

Product categories and subcategories

Sales territories

Calendar data

Product return records

### Dataset Scale

Dataset    Records

Sales  :  56,046

Customers (after cleaning)  :  18,152

Products  :  293

Returns  :  1,809

Calendar  :  912

Categories  :  4

Subcategories  :  37

Territories  :  10

4. Technologies Used

Python – Data processing and automation

Pandas – Data cleaning and manipulation

NumPy – Numerical operations

DuckDB – Analytical database

SQL – Business queries and analysis

Matplotlib – Data visualization

Seaborn – Data visualization library

Pytest – Automated testing

VS Code – Development environment

5. Data Cleaning and Preprocessing

The pipeline performs data profiling and cleaning across multiple datasets.

Key operations include:

Identifying missing values and duplicate records.

Removing exact duplicate customer records.

Handling missing and placeholder customer identifiers using status flags.

Identifying missing product attributes.

Converting date and numeric fields into appropriate formats.

Validating sales quantities and return records.

Saving cleaned datasets separately from raw data.

Cleaning summaries and logs are stored in the reports/ directory.

6. Database and SQL Analysis

The cleaned datasets are loaded into a DuckDB database containing eight analytical tables.

SQL queries are used to analyze:

Overall sales performance.

Monthly sales trends.

Top-selling products.

Territory-wise sales performance.

Product category performance.

Category-wise and product-wise return patterns.

Key Findings

56,046 sales records were analyzed.

84,174 units were sold.

Accessories recorded the highest sales volume by units.

Australia recorded the highest territory-wise unit sales.

Water Bottle – 30 oz. was the top-selling product by quantity.

The aggregate returned-to-sold unit ratio was approximately 2.17%.

Revenue and profit estimates are also explored using product price and cost fields. These are analytical estimates, not verified transaction-level financial figures.

7. Visualizations

Three visualizations were generated using Matplotlib:

Monthly Units Sold – Shows monthly sales volume trends.

Top 10 Products – Compares products by units sold.

Category Return Rates – Compares return-to-sales ratios across product categories.

Generated charts are available in the reports/ directory.