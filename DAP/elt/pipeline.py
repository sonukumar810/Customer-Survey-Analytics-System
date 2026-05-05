# ─────────────────────────────────────────────────────
# pipeline.py  -- Orchestrator: Extract -> Load -> Transform
# Uses the PUBLIC CSV URL (no credentials needed)
# ─────────────────────────────────────────────────────
"""
Runs the full ELT pipeline against your LIVE Google Sheet:

  Extract  -- fetch CSV from the public Google Sheets URL
  Load     -- save raw Excel to data/raw_responses.xlsx
  Transform-- clean, enrich, derive KPI fields
  Load     -- save processed Excel to data/processed_responses.xlsx

Usage:
  python elt/pipeline.py           # incremental (appends new rows)
  python elt/pipeline.py --full    # full refresh (overwrite everything)
"""

import sys
import os
import time

sys.path.insert(0, os.path.dirname(__file__))

from extract   import extract
from load      import load_raw, save_processed
from transform import transform


def run_pipeline(incremental: bool = True):
    start = time.time()
    SEP = "=" * 58
    print(f"\n{SEP}")
    print("  Customer Purchase Survey -- ELT Pipeline")
    print(f"{SEP}\n")

    # EXTRACT
    print("-- Phase 1: EXTRACT (Google Sheets public CSV) ----------")
    df_raw = extract()
    if df_raw.empty:
        print("No data extracted. Pipeline aborted.\n")
        return

    # LOAD (raw)
    print("\n-- Phase 2: LOAD (raw Excel) ----------------------------")
    df_raw = load_raw(df_raw, incremental=incremental)

    # TRANSFORM
    print("\n-- Phase 3: TRANSFORM -----------------------------------")
    df_proc = transform(df_raw)

    # LOAD (processed)
    print("\n-- Phase 4: LOAD (processed Excel) ----------------------")
    save_processed(df_proc)

    elapsed = time.time() - start
    print(f"\n{SEP}")
    print(f"  Pipeline complete in {elapsed:.1f}s")
    print(f"  Open Power BI -> data/processed_responses.xlsx")
    print(f"{SEP}\n")


if __name__ == "__main__":
    full = "--full" in sys.argv
    run_pipeline(incremental=not full)
