# Project Overview and Methodology

## Project title
Global E-commerce Sales Performance Dashboard

## Problem statement
E-commerce businesses generate transaction data across products, customers, regions and payment methods. Without a consolidated view, it becomes difficult to compare sales trends, measure profitability and identify top-performing products or markets. This project analyses the supplied transaction dataset and presents important business metrics through an interactive Power BI report.

## Objectives
1. Measure overall sales, profit, order volume, quantity and profit margin.
2. Compare sales performance across regions and product categories.
3. Identify monthly sales trends.
4. Identify the top 10 products by sales.
5. Review product-level sales and profitability.
6. Allow users to explore results using date, region and category slicers.

## Dataset summary
- Source file: `data/raw/sales.csv`
- Rows: 2,000
- Columns: 15
- Date coverage: 02 Jan 2023 to 31 Dec 2025
- Unique orders: 2,000
- Unique customers: 1,534
- Countries: 20
- Regions: 5
- Product categories: 4
- Payment methods: 4

## Tools and technologies
- Microsoft Excel: optional inspection and summary review
- Python and Pandas: data profiling and cleaning
- SQL: analytical queries
- Microsoft Power BI Desktop: data modelling, DAX measures and interactive report

## Methodology
1. Load the raw CSV.
2. Inspect column names, data types, missing values and duplicates.
3. Convert Order_Date to a date field and numeric measures to numeric types.
4. Remove rows only when essential order identifiers/dates are invalid; remove duplicate Order_ID values only if duplicates exist.
5. Retain negative-profit records because they represent possible loss-making transactions.
6. Create DAX measures for the five main KPIs.
7. Build the report pages and add slicers for interactive filtering.
8. Validate the report against the KPI totals from the cleaned dataset.

## Main KPI results (unfiltered dataset)
| KPI | Result |
|---|---:|
| Total Sales | 484,559.34 |
| Total Profit | 158,872.32 |
| Total Orders | 2,000 |
| Total Quantity | 7,115 |
| Profit Margin | 32.79% |
| Average Order Value | 242.28 |

## Data quality observations
- Missing cells in raw CSV: 0
- Duplicate full rows: 0
- Duplicate Order_IDs: 0
- Invalid dates: 0
- Negative-profit records: 272

## Limitations
- The dataset does not specify currency. Amounts are therefore shown without assuming INR or USD.
- Negative profit may reflect transaction-level losses; the dataset alone does not explain the reason.
- Customer names are used as provided in the dataset; distinct names are not necessarily verified unique real-world customers.
