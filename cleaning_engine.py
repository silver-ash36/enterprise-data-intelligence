import pandas as pd
import numpy as np

def clean_dataframe(df):

    before = len(df)

    df.dropna(how="all", inplace=True)
    df.replace(["", "N/A", "unknown", "null", "None"], np.nan, inplace=True)
    df.drop_duplicates(inplace=True)

    for col in df.select_dtypes(include=["object"]).columns:
        df[col] = df[col].astype(str).str.strip()

    after = len(df)

    report = {
        "Rows_Before": before,
        "Rows_After": after,
        "Removed_Rows": before - after,
        "Percent_Removed": round(((before - after) / before) * 100, 2) if before > 0 else 0
    }

    return df, report