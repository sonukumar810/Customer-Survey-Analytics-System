# ─────────────────────────────────────────────────────
# config.py  — Central settings for the ELT pipeline
# Columns taken from the REAL Google Sheet (May 2025)
# CSV URL:
#   https://docs.google.com/spreadsheets/d/e/
#   2PACX-1vSCe2wLLNNmuQfhKGqBuQ38m-Ed5IGgGbfVadvkAzn4M0hmmzWCuZYw0-LfbXRYV0SiKxdeBRo_pT2j
#   /pub?gid=113038691&single=true&output=csv
# ─────────────────────────────────────────────────────

# ── Public CSV URL (no credentials needed) ─────────────
# This is the published CSV export of the live Google Sheet.
GOOGLE_SHEET_CSV_URL = (
    "https://docs.google.com/spreadsheets/d/e/"
    "2PACX-1vSCe2wLLNNmuQfhKGqBuQ38m-Ed5IGgGbfVadvkAzn4M0hmmzWCuZYw0-LfbXRYV0SiKxdeBRo_pT2j"
    "/pub?gid=113038691&single=true&output=csv"
)

# ── (Optional) Google Sheets API — only needed for private sheets ──
GOOGLE_SHEET_ID    = "2PACX-1vSCe2wLLNNmuQfhKGqBuQ38m-Ed5IGgGbfVadvkAzn4M0hmmzWCuZYw0-LfbXRYV0SiKxdeBRo_pT2j"
GOOGLE_SHEET_RANGE = "Form responses 1!A:P"
CREDENTIALS_FILE   = "elt/credentials.json"

# ── Output paths ───────────────────────────────────────
RAW_OUTPUT_PATH       = "data/raw_responses.xlsx"
PROCESSED_OUTPUT_PATH = "data/processed_responses.xlsx"

# ── Exact column names from the real Google Sheet ─────
# (These are the raw header values in Row 1 of the CSV)
RAW_COLUMNS = [
    "Timestamp",
    "What is your age group?",
    "What is your occupation?",
    "What is your monthly income range?",
    "How often do you shop online?",
    "Which platform do you use the most?",
    "What is your average spending per purchase?",
    "What influences your purchase decision the most? (Select up to 2)",
    "How important are discounts when making a purchase?",
    "Do customer reviews affect your decision?",
    "Have you ever added items to cart but not purchased?",
    "If yes, why did you not complete the purchase? (Select all that apply)",
    "What influences you the most to buy a product?",
    "Which platform influences you the most?",
    "Rate your overall online shopping experience 1 (Very Poor) → 5 (Excellent)",
    "What improvement would make you shop more online? (Short answer)",
]

# ── Column name mapping → clean snake_case ─────────────
COLUMN_MAP = {
    "Timestamp"                                                                            : "timestamp",
    "What is your age group?"                                                              : "age_group",
    "What is your occupation?"                                                             : "occupation",
    "What is your monthly income range?"                                                   : "income",
    "How often do you shop online?"                                                        : "shopping_frequency",
    "Which platform do you use the most?"                                                  : "platform",
    "What is your average spending per purchase?"                                          : "spending",
    "What influences your purchase decision the most? (Select up to 2)"                   : "decision_factor",
    "How important are discounts when making a purchase?"                                  : "discount_importance",
    "Do customer reviews affect your decision?"                                            : "review_influence",
    "Have you ever added items to cart but not purchased?"                                 : "cart_abandonment",
    "If yes, why did you not complete the purchase? (Select all that apply)"               : "dropoff_reason",
    "What influences you the most to buy a product?"                                       : "ad_influence_type",
    "Which platform influences you the most?"                                              : "ad_platform",
    "Rate your overall online shopping experience 1 (Very Poor) → 5 (Excellent)"          : "experience_rating",
    "What improvement would make you shop more online? (Short answer)"                     : "improvement_suggestion",
}

# ── Standardisation / lookup maps ─────────────────────

AGE_GROUP_ORDER = ["Under 18", "18–24", "25–34", "35–44", "45–54", "55+"]

SPENDING_MIDPOINTS = {
    "< ₹500"           : 250,
    "₹500 – ₹2000"     : 1250,
    "₹2000 – ₹5000"    : 3500,
    "₹5000 – ₹10000"   : 7500,
    "> ₹10000"         : 12500,
    # fallback aliases
    "under 500"        : 250,
    "less than"        : 250,
}

FREQUENCY_SCORE = {
    "rarely"      : 1,
    "monthly"     : 1,
    "occasionally": 2,
    "weekly"      : 3,
    "daily"       : 4,
    "multiple"    : 4,
}

INCOME_MIDPOINTS = {
    "< ₹20,000"           : 15000,
    "₹20,000 – ₹50,000"   : 35000,
    "₹50,000 – ₹1,00,000" : 75000,
    "> ₹1,00,000"         : 125000,
}

DISCOUNT_SCORE = {
    "not important"  : 1,
    "somewhat"       : 2,
    "important"      : 3,
    "very important" : 4,
}

# ── Derived field thresholds ───────────────────────────
HIGH_INTENT_FREQ_MIN   = 3     # frequency_score >= this
HIGH_INTENT_SPEND_MIN  = 2000  # spending_numeric >= this (Rs)

PRICE_SENSITIVE_KEYWORDS = [
    "price", "discount", "offer", "deal", "cost", "cheap", "expensive", "budget"
]
