""""
Sales Analysis Project
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

PROJECT_DIR = Path(__file__).resolve().parent
DATA_FILE = PROJECT_DIR / "data" / "sales_data.csv"
RESULTS_DIR = PROJECT_DIR / "results"


def load_data(file_path: Path) -> pd.DataFrame:
    """Load sales data from a CSV file."""
    df = pd.read_csv(file_path)
    df['Date'] = pd.to_datetime(df['Order Date'])
    df["Revenue"] = df["Quantity"] * df["Unit Price"]
    return df

def summarize_sales(df: pd.DataFrame) -> None:
    """rint key sales metrics and summaries."""
    total_revenue = df["Revenue"].sum()
    total_orders = df["Order ID"].nunique()
    total_units = df["Quantity"].sum()

    average_order_value = total_revenue / total_orders 

    print("\n======Sales Summary======")
    print(f"Total Revenue: ${total_revenue:,.2f}")
    print(f"Total Orders: {total_orders}")
    print(f"Total Units Sold: {total_units}")
    print(f"Average Order Value: ${average_order_value:,.2f}")

    print("\n======REVENUE BY PRODUCT======")
    print(df.groupby("Product")["Revenue"].sum().sort_values(ascending=False))

    print("\n======REVENUE BY REGION======")
    print(df.groupby("Region")["Revenue"].sum().sort_values(ascending=False))

def create_charts(df: pd.DataFrame) -> None:
    """Save charts showing revenue by product and by month."""
    RESULTS_DIR.mkdir(exist_ok=True)

    product_revenue = df.groupby("Product")["Revenue"].sum().sort_values()
    product_revenue.plot(kind="barh", title="Revenue by Product", xlabel="Revenue ($)")
    plt.tight_layout()
    plt.savefig(RESULTS_DIR / "revenue_by_product.png", dpi=150)
    plt.close()
    
def main()-> None:
    df = load_data(DATA_FILE)
    summarize_sales(df)
    create_charts(df)
    print(f"\nCharts saved in: {RESULTS_DIR}")

if __name__ == "__main__":
    main()
