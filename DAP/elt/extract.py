# ─────────────────────────────────────────────────────
# extract.py  — Pull data from the public Google Sheet CSV
# ─────────────────────────────────────────────────────
"""
EXTRACT phase: reads the live survey responses from the
publicly published Google Sheets CSV URL.

No API key or credentials required — uses the pubhtml CSV export.

Returns a raw pandas DataFrame.
"""

import pandas as pd
from config import GOOGLE_SHEET_CSV_URL


def extract() -> pd.DataFrame:
    """
    Extract all form responses by reading the published CSV URL.
    Returns a raw DataFrame with original column names.
    """
    print("[EXTRACT] Fetching data from Google Sheets (public CSV)...")
    print(f"          URL: {GOOGLE_SHEET_CSV_URL[:80]}...")

    try:
        df = pd.read_csv(GOOGLE_SHEET_CSV_URL)
    except Exception as e:
        print(f"[ERROR] Could not fetch CSV: {e}")
        return pd.DataFrame()

    if df.empty:
        print("[WARN]  No data found in the sheet.")
        return df

    print(f"[OK]    Extracted {len(df)} rows x {len(df.columns)} columns")
    print(f"        Columns: {list(df.columns)}")
    return df


if __name__ == "__main__":
    df = extract()
    print(df.to_string())
