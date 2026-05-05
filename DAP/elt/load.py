# ─────────────────────────────────────────────────────
# load.py  — Save raw data to Excel (RAW stage)
# ─────────────────────────────────────────────────────
"""
LOAD phase (raw): saves the extracted DataFrame to
data/raw_responses.xlsx before any transformation.

Supports incremental append: if the file already exists,
only new rows (by timestamp) are appended.
"""

import os
import pandas as pd
from config import RAW_OUTPUT_PATH


def load_raw(df: pd.DataFrame, incremental: bool = True) -> pd.DataFrame:
    """
    Save (or append) raw survey data to Excel.

    Parameters
    ----------
    df          : freshly extracted DataFrame from Google Sheets
    incremental : if True, append only new rows (dedup by timestamp)

    Returns the DataFrame that was written.
    """
    if df.empty:
        print("⚠️   [LOAD-RAW] Empty DataFrame — nothing to save.")
        return df

    os.makedirs(os.path.dirname(RAW_OUTPUT_PATH), exist_ok=True)

    if incremental and os.path.exists(RAW_OUTPUT_PATH):
        print("📂  [LOAD-RAW] Existing file found — running incremental append…")
        existing = pd.read_excel(RAW_OUTPUT_PATH, dtype=str)

        # Determine which rows are truly new
        existing_timestamps = set(existing.get("Timestamp", pd.Series()).tolist())
        new_rows = df[~df["Timestamp"].isin(existing_timestamps)]

        if new_rows.empty:
            print("✅  [LOAD-RAW] No new rows — file is already up-to-date.")
            return existing

        combined = pd.concat([existing, new_rows], ignore_index=True)
        combined.to_excel(RAW_OUTPUT_PATH, index=False)
        print(f"✅  [LOAD-RAW] Appended {len(new_rows)} new rows → {RAW_OUTPUT_PATH}")
        return combined
    else:
        df.to_excel(RAW_OUTPUT_PATH, index=False)
        print(f"✅  [LOAD-RAW] Saved {len(df)} rows → {RAW_OUTPUT_PATH}")
        return df


def save_processed(df: pd.DataFrame, path: str = None):
    """
    Save the transformed (processed) DataFrame to Excel.
    Called at the end of the transform phase.
    """
    from config import PROCESSED_OUTPUT_PATH
    out = path or PROCESSED_OUTPUT_PATH
    os.makedirs(os.path.dirname(out), exist_ok=True)
    df.to_excel(out, index=False)
    print(f"✅  [LOAD-PROCESSED] Saved {len(df)} rows → {out}")
