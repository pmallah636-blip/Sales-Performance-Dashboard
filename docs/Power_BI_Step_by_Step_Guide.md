# Power BI Step-by-Step Guide

## 1. Import the dataset
1. Open Power BI Desktop.
2. Select **Home > Get data > Text/CSV**.
3. Select `data/clean/cleaned_global_ecommerce_sales.csv`.
4. Select **Transform Data**.
5. Confirm data types:
   - `Order_Date`: Date
   - `Quantity`, `Discount_Percent`: Whole number
   - `Unit_Price`, `Total_Sales`, `Shipping_Cost`, `Profit`: Decimal number
   - Remaining descriptive columns: Text
6. Select **Close & Apply**.
7. In the Data pane, rename the table to `Sales` if necessary.

## 2. Create DAX measures
Open `powerbi/DAX_Measures.txt`. Create the five main measures separately using **Modeling > New measure**:
- Total Sales
- Total Profit
- Total Orders
- Total Quantity
- Profit Margin %

Format `Profit Margin %` as Percentage with 2 decimal places. Format order and quantity counts as whole numbers.

## 3. Report pages and visuals

### Page 1 — Executive Overview
**Five KPI cards**
1. Total Sales
2. Total Profit
3. Total Orders
4. Total Quantity
5. Profit Margin %

**Three slicers**
1. `Order_Date` — Between date range
2. `Region` — Dropdown
3. `Product_Category` — Dropdown

**Charts**
- Monthly Sales Trend: Line chart; X-axis = Order_Date hierarchy (Year and Month); Y-axis = Total Sales.
- Region-wise Sales: Bar chart; Category/Axis = Region; Values = Total Sales.

### Page 2 — Product Performance Analysis
- Category-wise Sales: Donut chart; Legend = Product_Category; Values = Total Sales.
- Top 10 Products by Sales: Clustered bar chart; Axis = Product_Name; Values = Total Sales. In Filters on this visual, set Product_Name filter type to Top N, Top 10, By value = Total Sales, then select Apply filter.
- Product Sales vs Profit: Scatter chart; X-axis = Total Sales; Y-axis = Total Profit. Add Product_Name to Details/Values if available in the version of Power BI being used. Add Total Quantity to Size only if the visual remains readable.

### Page 3 — Product Performance Details
- Table visual with Product_Name, Total Sales, Total Profit, Total Quantity.
- Sort Total Sales descending.
- Keep the table large enough to read product names and values.

## 4. Sync slicers across pages
If the same date, region and category filters should apply across all report pages:
1. Select a slicer on Page 1.
2. Open **View > Sync slicers**.
3. In the Sync slicers pane, tick Sync for Page 2 and Page 3.
4. Repeat for the other two slicers.
5. Set Visibility according to whether you want each slicer visible on those pages.

## 5. Suggested layout and formatting
- Use a 16:9 report canvas.
- Use a consistent navy/blue/white theme.
- Put the report title at the top of Page 1.
- Place the five KPI cards in one row.
- Put the three slicers below the KPI row.
- Arrange charts with adequate spacing; avoid overlapping or excessive empty space.
- Use readable titles and data labels only where they improve interpretation.
- For cards, set Display units to None if you want full values rather than K notation.

## 6. Validate report numbers
With all slicers cleared and no page-level or visual-level filters applied, the dataset should show:
- Total Sales: 484,559.34
- Total Profit: 158,872.32
- Total Orders: 2,000
- Total Quantity: 7,115
- Profit Margin: 32.79%

If values are different, check:
- Date slicer is set to the full date range (2023-01-02 00:00:00 to 2025-12-31 00:00:00).
- No filters are active in Filters on this visual/page/all pages.
- All pages use the same intended slicer selections.
- The five KPI cards use the measures, not raw numeric columns.

## 7. Save and export
1. Save the Power BI report as `powerbi/dashboard.pbix`.
2. Keep the PBIX file in the project folder.
3. Use **File > Export > Export to PDF** to create a PDF copy for sharing.
4. Reopen the PBIX once before submission to confirm it works.

## 8. Important interpretation note
The CSV does not contain a currency-code column. Do not label the figures as INR, USD or another currency unless the data owner confirms the currency. Negative-profit records are retained for analysis and should be investigated as loss-making transactions rather than removed automatically.
