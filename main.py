
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "Data" / "Input"
OUTPUT_DIR = BASE_DIR / "Data" / "Output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

file_path = INPUT_DIR / "sales_data.xlsx"


def read_sales_data(file_path):
    df = pd.read_excel(file_path)
    return df


def main():
    try:
        df = pd.read_excel(file_path)
    except FileNotFoundError:
        print("Error: Excel file not found!")
        return
    except Exception as e:
        print(f"Error reading Excel file: {e}")
        return
    df["Revenue"] = df["Quantity"] * df["Unit Price"]

    total_revenue = df["Revenue"].sum()
    sales_by_product = df.groupby("Product")["Revenue"].sum()
    sales_by_city = df.groupby("City")["Revenue"].sum()
    report_path = OUTPUT_DIR / "sales_report.xlsx"
    summary = pd.DataFrame({
        "Metric": ["Total Revenue", "Total Orders", "Units Sold"],
        "Value": [
            total_revenue,
            len(df),
            df["Quantity"].sum()
        ]
    })
    with pd.ExcelWriter(report_path) as writer:
        
        df.to_excel(writer, sheet_name="All Sales", index=False)
        sales_by_product.to_excel(writer, sheet_name="By Product")
        sales_by_city.to_excel(writer, sheet_name="By City")
        summary.to_excel(writer, sheet_name="Summary", index=False)

    print(f"\nTotal Revenue: {total_revenue}")

    print("\nSales by Product:")
    print(sales_by_product)

    print("\nSales by City:")
    print(sales_by_city)

    print(f"\nReport saved to: {report_path}")



if __name__ == "__main__":
    main()
