import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(BASE_DIR, "data", "xyz_sales.db")

OUTPUT_SQL = os.path.join(BASE_DIR, "output", "output_sql.csv")
OUTPUT_PANDAS = os.path.join(BASE_DIR, "output", "output_pandas.csv")

AGE_MIN = 18
AGE_MAX = 35
