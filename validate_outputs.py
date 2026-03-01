import pandas as pd
from config import OUTPUT_SQL, OUTPUT_PANDAS


def validate():
    df_sql = pd.read_csv(OUTPUT_SQL, sep=';')
    df_pandas = pd.read_csv(OUTPUT_PANDAS, sep=';')

    if df_sql.equals(df_pandas):
        print("Validation Passed: Outputs are identical.")
    else:
        print("Validation Failed: Outputs differ.")


if __name__ == "__main__":
    validate()
