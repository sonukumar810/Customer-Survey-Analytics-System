# ─────────────────────────────────────────────────────
# generate_sample_data.py
# Generates synthetic data matching the REAL Google Sheet
# columns exactly (May 2025 structure, 16 columns)
# ─────────────────────────────────────────────────────
"""
Run this to create demo data WITHOUT needing real responses:

  python elt/generate_sample_data.py

Produces:
  data/sample_data.xlsx          -- 200 synthetic raw rows
  data/processed_responses.xlsx  -- cleaned + enriched (Power BI ready)
"""

import os
import sys
import random
import pandas as pd
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(__file__))
from transform import transform
from load import save_processed

random.seed(42)
N = 200

# ── Options matching real form ─────────────────────────
AGE_GROUPS   = ["Under 18", "18-24", "25-34", "35-44", "45-54", "55+"]
AGE_W        = [0.05, 0.30, 0.35, 0.18, 0.08, 0.04]

OCCUPATIONS  = ["Student", "Working Professional", "Self-Employed", "Homemaker", "Retired"]
OCC_W        = [0.30, 0.42, 0.15, 0.08, 0.05]

INCOMES      = ["< Rs 20,000", "Rs 20,000 - Rs 50,000", "Rs 50,000 - Rs 1,00,000", "> Rs 1,00,000"]
INC_W        = [0.25, 0.40, 0.25, 0.10]

FREQUENCIES  = ["Rarely", "Monthly", "Weekly", "Daily"]
FREQ_W       = [0.10, 0.30, 0.40, 0.20]

PLATFORMS    = ["Amazon", "Flipkart", "Meesho", "Myntra", "Nykaa", "Others"]
PLAT_W       = [0.38, 0.28, 0.14, 0.10, 0.06, 0.04]

SPENDINGS    = ["< Rs 500", "Rs 500 - Rs 2000", "Rs 2000 - Rs 5000", "Rs 5000 - Rs 10000", "> Rs 10000"]
SPEND_W      = [0.08, 0.30, 0.35, 0.18, 0.09]

DECISION_FACTORS = [
    "Price",
    "Discounts/Offers",
    "Brand",
    "Reviews",
    "Price, Discounts/Offers",
    "Brand, Reviews",
    "Discounts/Offers, Brand",
]
DEC_W = [0.15, 0.20, 0.12, 0.18, 0.15, 0.10, 0.10]

DISCOUNT_IMP = ["Not Important", "Somewhat Important", "Important", "Very Important"]
DISC_W       = [0.08, 0.22, 0.35, 0.35]

REVIEW_INF   = ["Rarely", "Sometimes", "Often", "Always"]
REV_W        = [0.10, 0.30, 0.35, 0.25]

CART_ABANDON = ["Yes", "No"]
CART_W       = [0.55, 0.45]

DROPOFF_REASONS = [
    "High price",
    "Extra delivery charges",
    "Payment issues",
    "Better price elsewhere",
    "Just browsing",
    "High price, Extra delivery charges",
    "",  # for No-cart-abandon rows
]
AD_INFLUENCE = ["Social media ads", "Word of mouth", "Influencer recommendations", "Search ads", "TV ads"]
AD_INF_W     = [0.35, 0.20, 0.20, 0.15, 0.10]

AD_PLATFORMS = ["Instagram", "YouTube", "Facebook", "Google", "Twitter/X"]
AD_PLAT_W    = [0.38, 0.30, 0.18, 0.10, 0.04]

RATINGS       = [1, 2, 3, 4, 5]
RATING_W      = [0.04, 0.08, 0.20, 0.40, 0.28]

IMPROVEMENTS = [
    "Better delivery speed",
    "Lower prices",
    "More discounts",
    "Easier returns",
    "Better product quality",
    "More payment options",
]


def generate(n: int) -> pd.DataFrame:
    rows = []
    base = datetime(2026, 1, 1, 9, 0)

    for i in range(n):
        ts = base + timedelta(minutes=random.randint(0, 60 * 24 * 120))
        has_cart = random.choices(CART_ABANDON, weights=CART_W)[0]
        dropoff = random.choice(DROPOFF_REASONS[:6]) if has_cart == "Yes" else ""

        rows.append({
            "Timestamp":                                                              ts.strftime("%m/%d/%Y %H:%M:%S"),
            "What is your age group?":                                                random.choices(AGE_GROUPS, weights=AGE_W)[0],
            "What is your occupation?":                                               random.choices(OCCUPATIONS, weights=OCC_W)[0],
            "What is your monthly income range?":                                     random.choices(INCOMES, weights=INC_W)[0],
            "How often do you shop online?":                                          random.choices(FREQUENCIES, weights=FREQ_W)[0],
            "Which platform do you use the most?":                                    random.choices(PLATFORMS, weights=PLAT_W)[0],
            "What is your average spending per purchase?":                            random.choices(SPENDINGS, weights=SPEND_W)[0],
            "What influences your purchase decision the most? (Select up to 2)":     random.choices(DECISION_FACTORS, weights=DEC_W)[0],
            "How important are discounts when making a purchase?":                    random.choices(DISCOUNT_IMP, weights=DISC_W)[0],
            "Do customer reviews affect your decision?":                              random.choices(REVIEW_INF, weights=REV_W)[0],
            "Have you ever added items to cart but not purchased?":                   has_cart,
            "If yes, why did you not complete the purchase? (Select all that apply)": dropoff,
            "What influences you the most to buy a product?":                         random.choices(AD_INFLUENCE, weights=AD_INF_W)[0],
            "Which platform influences you the most?":                                random.choices(AD_PLATFORMS, weights=AD_PLAT_W)[0],
            "Rate your overall online shopping experience 1 (Very Poor) \u2192 5 (Excellent)": random.choices(RATINGS, weights=RATING_W)[0],
            "What improvement would make you shop more online? (Short answer)":       random.choice(IMPROVEMENTS),
        })

    return pd.DataFrame(rows)


if __name__ == "__main__":
    print("Generating synthetic survey data...")

    df_raw = generate(N)
    os.makedirs("data", exist_ok=True)

    raw_path = "data/sample_data.xlsx"
    df_raw.to_excel(raw_path, index=False)
    print(f"Raw data saved -> {raw_path}  ({len(df_raw)} rows)")

    df_proc = transform(df_raw)
    save_processed(df_proc, "data/processed_responses.xlsx")

    print("Done! Use data/processed_responses.xlsx in Power BI.")
