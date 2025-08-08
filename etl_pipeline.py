import sqlite3
import pandas as pd
import yaml
from transform import transform

def load_config():
    with open("config.yaml") as f:
        return yaml.safe_load(f)

def extract(path):
    return pd.read_csv(path, delimiter="\t")

def load(df, db_path, table_name):
    conn = sqlite3.connect(db_path)
    df.to_sql(table_name, conn, if_exists='replace', index=False)
    conn.close()
    print(f"✅ Loaded {len(df)} rows into '{table_name}' in '{db_path}'")

def run_etl():
    config = load_config()
    print("🚀 Starting ETL for Customer Personality Dataset")

    raw_df = extract(config["source_csv"])
    print("📥 Data extracted.")

    clean_df = transform(raw_df)
    print("🧹 Data transformed.")

    load(clean_df, config["database"], config["table"])
    print("🏁 ETL complete!")

if __name__ == "__main__":
    run_etl()
