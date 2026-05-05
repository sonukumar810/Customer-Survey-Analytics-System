# ─────────────────────────────────────────────────────
# transform.py  -- Clean, standardise, and enrich data
# Aligned with REAL Google Sheet columns (May 2025)
# ─────────────────────────────────────────────────────
"""
TRANSFORM phase (real column names):
  1. Rename all 16 columns to clean snake_case
  2. Strip whitespace / standardise text
  3. Parse timestamp
  4. Convert range strings to numeric midpoints:
       spending_numeric, income_numeric, frequency_score,
       discount_score, experience_rating_num
  5. Derive KPI flags:
       high_intent_user   -- frequent + high spending
       price_sensitive    -- decision driven by price/discount
       dropoff_flag       -- cart was abandoned
       dropoff_risk_score -- composite 0-5

Returns an enriched DataFrame ready for Power BI.
"""

import re
import pandas as pd

from config import (
    COLUMN_MAP,
    AGE_GROUP_ORDER,
    SPENDING_MIDPOINTS,
    FREQUENCY_SCORE,
    INCOME_MIDPOINTS,
    DISCOUNT_SCORE,
    HIGH_INTENT_FREQ_MIN,
    HIGH_INTENT_SPEND_MIN,
    PRICE_SENSITIVE_KEYWORDS,
)


# ─── helpers ──────────────────────────────────────────

def _clean(s) -> str:
    if pd.isna(s):
        return ""
    return re.sub(r"\s+", " ", str(s).strip())


def _map_spending(val: str) -> float:
    v = val.lower().replace(",", "").replace("rs", "").replace("inr", "").strip()
    for key, mid in SPENDING_MIDPOINTS.items():
        if key.lower() in v:
            return float(mid)
    # bare number
    nums = re.findall(r"\d+", v)
    if nums:
        return float(nums[0])
    return None


def _map_income(val: str) -> float:
    v = val.lower().replace(",", "").strip()
    for key, mid in INCOME_MIDPOINTS.items():
        if key.lower().replace(",", "") in v:
            return float(mid)
    nums = re.findall(r"\d+", v)
    if nums:
        return float(nums[0])
    return None


def _map_frequency(val: str) -> int:
    v = val.lower()
    for key, score in FREQUENCY_SCORE.items():
        if key in v:
            return score
    return None


def _map_discount(val: str) -> int:
    v = val.lower()
    for key, score in DISCOUNT_SCORE.items():
        if key in v:
            return score
    return None


def _parse_rating(val) -> float:
    """Extract the first integer from strings like '4', '4 - Good', or plain int 4."""
    if pd.isna(val):
        return None
    try:
        f = float(val)
        if 1 <= f <= 5:
            return f
    except (ValueError, TypeError):
        pass
    nums = re.findall(r"\d+", str(val))
    return float(nums[0]) if nums else None


def _is_price_sensitive(val: str) -> bool:
    v = val.lower()
    return any(kw in v for kw in PRICE_SENSITIVE_KEYWORDS)


def _dropoff_risk_score(row) -> int:
    score = 0
    if row.get("dropoff_flag", False):
        score += 1
    if row.get("price_sensitive", False):
        score += 1
    freq = row.get("frequency_score") or 0
    if freq <= 1:
        score += 1
    spend = row.get("spending_numeric") or 0
    if spend < 1000:
        score += 1
    rating = row.get("experience_rating_num") or 3
    if rating <= 2:
        score += 1
    return score


# ─── main ─────────────────────────────────────────────

def transform(df: pd.DataFrame) -> pd.DataFrame:
    print("[TRANSFORM] Starting...")

    if df.empty:
        print("[WARN] Empty DataFrame -- nothing to transform.")
        return df

    # 1. Rename columns
    df = df.rename(columns={k: v for k, v in COLUMN_MAP.items() if k in df.columns})

    # 2. Clean strings
    str_cols = df.select_dtypes(include="object").columns
    for col in str_cols:
        df[col] = df[col].apply(_clean)
    df.replace("", pd.NA, inplace=True)

    # 3. Parse timestamp
    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce", dayfirst=False)
        df["response_date"] = df["timestamp"].dt.date
        df["response_hour"] = df["timestamp"].dt.hour

    # 4. Numeric conversions
    if "spending" in df.columns:
        df["spending_numeric"] = df["spending"].fillna("").apply(_map_spending)

    if "income" in df.columns:
        df["income_numeric"] = df["income"].fillna("").apply(_map_income)

    if "shopping_frequency" in df.columns:
        df["frequency_score"] = df["shopping_frequency"].fillna("").apply(_map_frequency)

    if "discount_importance" in df.columns:
        df["discount_score"] = df["discount_importance"].fillna("").apply(_map_discount)

    if "experience_rating" in df.columns:
        df["experience_rating_num"] = df["experience_rating"].apply(_parse_rating)

    # 5. Age group ordering
    if "age_group" in df.columns:
        df["age_group"] = pd.Categorical(
            df["age_group"], categories=AGE_GROUP_ORDER, ordered=True
        )

    # 6. Derived KPI flags
    df["high_intent_user"] = (
        (df.get("frequency_score", pd.Series(dtype=float)).fillna(0) >= HIGH_INTENT_FREQ_MIN)
        & (df.get("spending_numeric", pd.Series(dtype=float)).fillna(0) >= HIGH_INTENT_SPEND_MIN)
    )

    # price_sensitive: decision_factor or dropoff_reason mentions price/discount
    combined_text = (
        df.get("decision_factor", pd.Series(dtype=str)).fillna("") + " "
        + df.get("dropoff_reason", pd.Series(dtype=str)).fillna("")
    )
    df["price_sensitive"] = combined_text.apply(_is_price_sensitive)

    # dropoff_flag: cart_abandonment answered "Yes"
    df["dropoff_flag"] = (
        df.get("cart_abandonment", pd.Series(dtype=str))
        .fillna("")
        .str.lower()
        .str.strip()
        .eq("yes")
    )

    # dropoff_risk_score: composite 0-5
    df["dropoff_risk_score"] = df.apply(_dropoff_risk_score, axis=1)

    # 7. Reorder: base cols first, then derived
    derived = [
        "spending_numeric", "income_numeric", "frequency_score",
        "discount_score", "experience_rating_num",
        "response_date", "response_hour",
        "high_intent_user", "price_sensitive", "dropoff_flag", "dropoff_risk_score",
    ]
    existing_derived = [c for c in derived if c in df.columns]
    base_cols = [c for c in df.columns if c not in existing_derived]
    df = df[base_cols + existing_derived]

    # 8. Drop fully empty rows
    df.dropna(how="all", inplace=True)

    # Summary
    n = len(df)
    hi  = int(df["high_intent_user"].sum())  if "high_intent_user" in df.columns else 0
    ps  = int(df["price_sensitive"].sum())   if "price_sensitive"  in df.columns else 0
    sp  = df["spending_numeric"].mean()       if "spending_numeric" in df.columns else 0
    rat = df["experience_rating_num"].mean()  if "experience_rating_num" in df.columns else 0

    print(f"[OK]    {n} rows | {len(df.columns)} columns")
    print(f"        High Intent     : {hi} ({hi/max(n,1)*100:.1f}%)")
    print(f"        Price Sensitive : {ps} ({ps/max(n,1)*100:.1f}%)")
    print(f"        Avg Spending    : Rs {sp:,.0f}")
    print(f"        Avg Rating      : {rat:.2f} / 5")

    return df


if __name__ == "__main__":
    from extract import extract
    df = transform(extract())
    print(df.to_string())
