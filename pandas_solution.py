import pandas as pd
from db_utils import get_connection, close_connection
from config import DB_PATH, OUTPUT_PANDAS, AGE_MIN, AGE_MAX


def fetch_data_pandas():
    conn = get_connection(DB_PATH)
    try:
        sales = pd.read_sql("SELECT * FROM Sales", conn)
        orders = pd.read_sql("SELECT * FROM Orders", conn)
        customers = pd.read_sql("SELECT * FROM Customer", conn)
        items = pd.read_sql("SELECT * FROM Items", conn)

        df = (
            sales.merge(orders, on="order_id")
                 .merge(customers, on="customer_id")
                 .merge(items, on="item_id")
        )

        df = df[
            (df["age"].between(AGE_MIN, AGE_MAX)) &
            (df["quantity"].notnull())
        ]

        grouped = (
            df.groupby(["customer_id", "age", "item_name"])["quantity"]
              .sum()
              .reset_index()
        )

        grouped = grouped[grouped["quantity"] > 0]
        grouped["quantity"] = grouped["quantity"].astype(int)

        grouped.columns = ["Customer", "Age", "Item", "Quantity"]

        return grouped

    except Exception as e:
        print(f"Pandas processing failed: {e}")
        return pd.DataFrame()

    finally:
        close_connection(conn)


def write_csv(df):
    try:
        df.to_csv(OUTPUT_PANDAS, sep=';', index=False)
    except Exception as e:
        print(f"CSV writing failed: {e}")


if __name__ == "__main__":
    df = fetch_data_pandas()
    write_csv(df)
    print("Pandas solution completed.")
