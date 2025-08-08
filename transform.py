import pandas as pd

def transform(df):
    # Clean column names early
    df.columns = [c.strip().replace(" ", "_").lower() for c in df.columns]

    # Now it's safe to refer to lowercase column names
    df = df.dropna(subset=["income"])
    
    # Parse join date
    df["dt_customer"] = pd.to_datetime(df["dt_customer"], errors='coerce')
    
    # Create total number of children
    df["total_children"] = df["kidhome"] + df["teenhome"]

    # Calculate total spend
    spend_cols = [
        "mntwines", "mntfruits", "mntmeatproducts",
        "mntfishproducts", "mntsweetproducts", "mntgoldprods"
    ]
    df["total_spent"] = df[spend_cols].sum(axis=1)

    # Calculate average spend per deal
    df["avg_spend_per_deal"] = df["total_spent"] / (df["numdealspurchases"] + 1)

    return df
