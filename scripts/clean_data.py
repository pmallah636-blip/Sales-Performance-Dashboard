from pathlib import Path
import pandas as pd
import json

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "sales.csv"
CLEAN = ROOT / "data" / "clean" / "cleaned_global_ecommerce_sales.csv"
REPORT = ROOT / "reports" / "data_quality_report.json"

def main():
    if not RAW.exists():
        raise FileNotFoundError(f"Raw data file not found: {RAW}")

    raw = pd.read_csv(RAW)
    df = raw.copy()

    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype("string").str.strip()

    df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

    numeric_cols = [
        "Quantity", "Unit_Price", "Discount_Percent",
        "Total_Sales", "Shipping_Cost", "Profit"
    ]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Remove rows only when essential fields are invalid.
    df = df.dropna(subset=["Order_ID", "Order_Date"]).drop_duplicates(
        subset=["Order_ID"]
    ).copy()

    CLEAN.parent.mkdir(parents=True, exist_ok=True)
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAN, index=False, date_format="%Y-%m-%d")

    total_sales = float(df["Total_Sales"].sum())
    total_profit = float(df["Profit"].sum())
    total_orders = int(df["Order_ID"].nunique())
    total_quantity = int(df["Quantity"].sum())

    report = {
        "raw_rows": int(len(raw)),
        "cleaned_rows": int(len(df)),
        "raw_columns": int(len(raw.columns)),
        "missing_values_raw_total": int(raw.isna().sum().sum()),
        "duplicate_full_rows_raw": int(raw.duplicated().sum()),
        "duplicate_order_ids_raw": int(raw["Order_ID"].duplicated().sum()),
        "invalid_dates_raw": int(pd.to_datetime(raw["Order_Date"], errors="coerce").isna().sum()),
        "negative_profit_rows": int((df["Profit"] < 0).sum()),
        "total_sales": round(total_sales, 2),
        "total_profit": round(total_profit, 2),
        "total_orders": total_orders,
        "total_quantity": total_quantity,
        "profit_margin_percent": round(
            total_profit / total_sales * 100 if total_sales else 0, 2
        ),
    }
    REPORT.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print("Cleaning complete.")
    print(f"Clean file: {CLEAN}")
    print(f"Rows: {len(df):,}")

if __name__ == "__main__":
    main()
