# Global E-commerce Sales Performance Dashboard

An interactive Microsoft Power BI project built using the supplied global e-commerce sales CSV.

## Project at a glance
This project analyses **2,000 sales records** across **20 countries**, **5 regions** and **4 product categories**. It focuses on revenue, profit, order volume, quantity, sales trends and product performance.

## Main dashboard KPIs
| KPI | Unfiltered dataset value |
|---|---:|
| Total Sales | 484,559.34 |
| Total Profit | 158,872.32 |
| Total Orders | 2,000 |
| Total Quantity | 7,115 |
| Profit Margin | 32.79% |

*The CSV does not specify a currency. Amounts are intentionally shown without an INR/USD symbol.*

## Report pages
### Page 1 — Executive Overview
- 5 KPI cards: Total Sales, Total Profit, Total Orders, Total Quantity, Profit Margin
- 3 slicers: Order Date, Region, Product Category
- Monthly Sales Trend line chart
- Region-wise Sales bar chart

### Page 2 — Product Performance Analysis
- Category-wise Sales donut chart
- Top 10 Products by Sales bar chart
- Product Sales vs Profit scatter chart

### Page 3 — Product Performance Details
- Product-level table with Product Name, Total Sales, Total Profit and Total Quantity

## Folder structure
```text
Global_Ecommerce_Sales_PowerBI_Project/
│
├── data/
│   ├── raw/
│   │   └── sales.csv
│   └── clean/
│       └── cleaned_global_ecommerce_sales.csv
│
├── docs/
│   ├── Power_BI_Step_by_Step_Guide.md
│   ├── Project_Overview_and_Methodology.md
│   └── Data_Dictionary.md
│
├── powerbi/
│   ├── dashboard.pbix              # Save your actual Power BI report here
│   └── DAX_Measures.txt
│
├── reports/
│   ├── data_quality_report.json
│   └── Data_Quality_and_KPI_Review.xlsx
│
├── scripts/
│   └── clean_data.py
│
├── sql/
│   └── analysis_queries.sql
│
└── README.md
```

## Tools used
- Power BI Desktop — dashboard and interactive visuals
- DAX — KPI calculations
- Power Query — data type checks and transformation
- Python (Pandas) — repeatable data cleaning and profiling
- SQL — business analysis queries

## Getting started
1. Open Power BI Desktop.
2. Import `data/clean/cleaned_global_ecommerce_sales.csv` using **Home > Get data > Text/CSV**.
3. Select **Transform Data**, check column types, then choose **Close & Apply**.
4. Rename the table to `Sales` if required.
5. Create the measures from `powerbi/DAX_Measures.txt`.
6. Follow `docs/Power_BI_Step_by_Step_Guide.md` to create and validate the report.
7. Save your actual report as `powerbi/dashboard.pbix`.

## Data preparation and quality
- Raw records: 2,000
- Cleaned records: 2,000
- Missing values in the raw file: 0
- Duplicate full rows: 0
- Duplicate Order_ID values: 0
- Invalid dates: 0
- Negative-profit rows: 272

Negative-profit rows are retained for investigation and are not automatically treated as data errors.

## SQL
Example analytical queries are available in `sql/analysis_queries.sql`, including:
- Overall KPI summary
- Region-wise performance
- Category-wise performance
- Top 10 products
- Country-wise sales
- Customer segment analysis
- Payment method analysis
- Loss-making transactions

## Important notes
- **PBIX file:** `dashboard.pbix` must be the actual report saved from Power BI Desktop. Do not create an empty text file with a `.pbix` extension. The ZIP I am providing includes the project sources and documentation; keep/copy your working PBIX into `powerbi/`.
- **Currency:** The source CSV does not include a currency code. Do not assume INR or USD.
- **Filter validation:** When validating the overall KPIs, clear all slicers and visual/page/report filters. The full-data values should match the KPI table above.
- **Date range:** 02 Jan 2023 to 31 Dec 2025.

## Project explanation
"This project analyses global e-commerce sales data using Python, SQL and Power BI. I checked and prepared the data, created DAX measures for five key performance indicators, and built a three-page interactive report. The report helps users compare monthly sales, regional performance, product categories and product profitability using date, region and category filters."
