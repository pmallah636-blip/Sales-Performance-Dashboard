# Data Dictionary

The table below describes the fields in the supplied sales CSV.

| Column | Meaning | Expected type | Use in analysis |
|---|---|---|---|
| Order_ID | Unique order identifier | Text | Count distinct orders |
| Order_Date | Date on which the order was recorded | Date | Date slicer and monthly trend |
| Customer_Name | Customer name recorded in the source | Text | Customer analysis |
| Customer_Segment | Customer grouping | Text | Segment analysis |
| Country | Customer/order country | Text | Country analysis |
| Region | Geographic region | Text | Region slicer and region chart |
| Product_Category | Broad product category | Text | Category slicer and donut chart |
| Product_Name | Product name | Text | Top products and detail table |
| Quantity | Units ordered | Whole number | Total quantity KPI |
| Unit_Price | Price per unit | Decimal number | Transaction/product context |
| Discount_Percent | Discount percentage applied | Whole number | Discount analysis |
| Total_Sales | Sales amount for the order | Decimal number | Total Sales KPI and charts |
| Shipping_Cost | Shipping cost recorded for the order | Decimal number | Shipping analysis |
| Profit | Profit recorded for the order | Decimal number | Total Profit KPI and profitability analysis |
| Payment_Method | Payment method used | Text | Payment method analysis |

**Currency note:** There is no currency-code field in the CSV. Keep amounts without a currency symbol until the source owner confirms the currency.
