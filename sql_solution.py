import csv
from db_utils import get_connection, close_connection
from config import DB_PATH, OUTPUT_SQL, AGE_MIN, AGE_MAX


def fetch_data_sql():
    query = f"""
        SELECT 
            c.customer_id AS Customer,
            c.age AS Age,
            i.item_name AS Item,
            CAST(SUM(s.quantity) AS INTEGER) AS Quantity
        FROM Sales s
        JOIN Orders o ON s.order_id = o.order_id
        JOIN Customer c ON o.customer_id = c.customer_id
        JOIN Items i ON s.item_id = i.item_id
        WHERE c.age BETWEEN {AGE_MIN} AND {AGE_MAX}
          AND s.quantity IS NOT NULL
        GROUP BY c.customer_id, c.age, i.item_name
        HAVING SUM(s.quantity) > 0
        ORDER BY c.customer_id;
    """
    conn = get_connection(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute(query)
        return cursor.fetchall()
    except Exception as e:
        print(f"SQL execution failed: {e}")
        return []
    finally:
        close_connection(conn)


def write_csv(data):
    try:
        with open(OUTPUT_SQL, mode='w', newline='') as file:
            writer = csv.writer(file, delimiter=';')
            writer.writerow(["Customer", "Age", "Item", "Quantity"])
            writer.writerows(data)
    except Exception as e:
        print(f"CSV writing failed: {e}")


if __name__ == "__main__":
    results = fetch_data_sql()
    write_csv(results)
    print("SQL solution completed.")
