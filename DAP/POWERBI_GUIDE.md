# POWER BI DASHBOARD GUIDE
## Customer Purchase Survey Analytics System
### Based on REAL Google Sheet columns (16 fields)

---

## Prerequisites
- Power BI Desktop (free from [powerbi.microsoft.com](https://powerbi.microsoft.com))
- `data/processed_responses.xlsx` generated  
  Run `python elt/generate_sample_data.py` for demo data, OR  
  Run `python elt/pipeline.py` to pull live Google Sheet data

---

## Step 1 — Connect Data Source

1. Open **Power BI Desktop**
2. Click **Get Data → Excel Workbook**
3. Browse to:
   ```
   C:\Users\vaibh\OneDrive\Desktop\dap\data\processed_responses.xlsx
   ```
4. Select **Sheet1** → Click **Load**

---

## Step 2 — Set Column Data Types

In **Data view** (table icon, left sidebar), set these types:

| Column | Power BI Type |
|--------|--------------|
| `timestamp` | Date/Time |
| `response_date` | Date |
| `spending_numeric` | Decimal Number |
| `income_numeric` | Decimal Number |
| `frequency_score` | Whole Number |
| `discount_score` | Whole Number |
| `experience_rating_num` | Decimal Number |
| `dropoff_risk_score` | Whole Number |
| `high_intent_user` | True/False |
| `price_sensitive` | True/False |
| `dropoff_flag` | True/False |
| `age_group` | Text |
| `platform` | Text |
| `occupation` | Text |
| `ad_influence_type` | Text |
| `ad_platform` | Text |
| All other text cols | Text |

---

## Step 3 — Create DAX Measures

Go to **Modeling → New Measure** for each:

```dax
Total Responses = COUNTROWS('processed_responses')
```

```dax
Average Spending = AVERAGE('processed_responses'[spending_numeric])
```

```dax
Avg Experience Rating = AVERAGE('processed_responses'[experience_rating_num])
```

```dax
High Intent Users = 
CALCULATE(
    COUNTROWS('processed_responses'),
    'processed_responses'[high_intent_user] = TRUE()
)
```

```dax
High Intent % = 
DIVIDE([High Intent Users], [Total Responses], 0) * 100
```

```dax
Price Sensitive Count = 
CALCULATE(
    COUNTROWS('processed_responses'),
    'processed_responses'[price_sensitive] = TRUE()
)
```

```dax
Drop-off Rate % = 
DIVIDE(
    CALCULATE(
        COUNTROWS('processed_responses'),
        'processed_responses'[dropoff_flag] = TRUE()
    ),
    [Total Responses], 0
) * 100
```

```dax
Avg Drop-off Risk = AVERAGE('processed_responses'[dropoff_risk_score])
```

```dax
Avg Discount Score = AVERAGE('processed_responses'[discount_score])
```

---

## Step 4 — Build the Dashboard

### Page 1: Overview

#### 4.1 — KPI Cards (top row, 5 cards)

| Card Title | Measure | Format |
|------------|---------|--------|
| Total Responses | `[Total Responses]` | Whole number |
| Avg Spending / Purchase | `[Average Spending]` | ₹ #,##0 |
| High Intent Users | `[High Intent %]` | 0.0% |
| Drop-off Rate | `[Drop-off Rate %]` | 0.0% |
| Avg Experience Rating | `[Avg Experience Rating]` | 0.0 |

---

#### 4.2 — Age Group vs Avg Spending (Clustered Bar Chart)

- **Visual**: Clustered Bar Chart
- **Y-Axis (Category)**: `age_group`
- **X-Axis (Values)**: `[Average Spending]`
- **Sort**: by Value, Descending
- **Title**: "Avg Spending by Age Group"

---

#### 4.3 — Platform Preference (Pie Chart)

- **Visual**: Pie Chart
- **Legend**: `platform`
- **Values**: `[Total Responses]`
- **Title**: "Preferred Shopping Platform"

---

#### 4.4 — Purchase Decision Factors (Horizontal Bar)

- **Visual**: Clustered Bar Chart
- **Y-Axis**: `decision_factor`
- **X-Axis**: `[Total Responses]`
- **Sort**: by Value, Descending
- **Title**: "What Drives Purchase Decisions"

---

#### 4.5 — Drop-off Reasons (Horizontal Bar)

- **Visual**: Clustered Bar Chart
- **Filter**: `dropoff_flag = TRUE`
- **Y-Axis**: `dropoff_reason`
- **X-Axis**: `[Total Responses]`
- **Title**: "Why Customers Abandon Carts"

---

#### 4.6 — Ad Influence Type (Donut Chart)

- **Visual**: Donut Chart
- **Legend**: `ad_influence_type`
- **Values**: `[Total Responses]`
- **Title**: "What Influences Purchase Most"

---

#### 4.7 — Ad Platform Influence (Donut Chart)

- **Visual**: Donut Chart
- **Legend**: `ad_platform`
- **Values**: `[Total Responses]`
- **Title**: "Which Platform Influences Most"

---

### Page 2: Segmentation

#### 4.8 — Shopping Frequency Distribution (Column Chart)

- **Visual**: Clustered Column Chart
- **X-Axis**: `shopping_frequency`
- **Y-Axis**: `[Total Responses]`
- **Title**: "Shopping Frequency"

---

#### 4.9 — Occupation vs Spending (Matrix)

- **Visual**: Matrix
- **Rows**: `occupation`
- **Values**: `[Average Spending]`, `[Total Responses]`
- **Conditional Formatting**: ON for Average Spending

---

#### 4.10 — Discount Importance by Age (Stacked Bar)

- **Visual**: Stacked Bar Chart
- **Y-Axis**: `age_group`
- **X-Axis**: `[Total Responses]`
- **Legend**: `discount_importance`
- **Title**: "Discount Importance by Age Group"

---

#### 4.11 — Cart Abandonment by Platform (Stacked Column)

- **Visual**: Stacked Column Chart
- **X-Axis**: `platform`
- **Y-Axis**: `[Total Responses]`
- **Legend**: `cart_abandonment`
- **Title**: "Cart Abandonment by Platform"

---

#### 4.12 — Experience Rating Distribution (Column Chart)

- **Visual**: Clustered Column Chart
- **X-Axis**: `experience_rating` (or `experience_rating_num`)
- **Y-Axis**: `[Total Responses]`
- **Title**: "Overall Experience Rating (1–5)"

---

#### 4.13 — Drop-off Risk Gauge

- **Visual**: Gauge
- **Value**: `[Avg Drop-off Risk]`
- **Min**: 0  |  **Max**: 5  |  **Target**: 2
- **Title**: "Avg Drop-off Risk Score (0–5)"

---

## Step 5 — Slicers (Filters)

Add these **Slicer** visuals on both pages:

| Slicer | Field |
|--------|-------|
| Age Group | `age_group` |
| Platform | `platform` |
| Occupation | `occupation` |
| Date Range | `response_date` |
| Cart Abandoned | `cart_abandonment` |

---

## Step 6 — Apply Dark Theme

1. **View → Themes → Customize current theme**
2. Use:
   - Background: `#070711`
   - Card background: `#13131F`
   - Accent: `#6C63FF`
   - Positive: `#6BCB77`
   - Negative: `#FF6B6B`
3. Save theme as `survey_dark.json` → reuse across reports

---

## Step 7 — Enable Refresh from Live Sheet

Since the pipeline writes to a local Excel file:

1. After new form submissions, run:
   ```
   python elt/pipeline.py
   ```
   (or double-click `elt/run_pipeline.bat`)

2. In Power BI Desktop, click **Refresh** (Home tab)

3. **For automated refresh (Power BI Service)**:
   - Publish `.pbix` to Power BI Service
   - Set up **On-premises data gateway**
   - Configure **Scheduled Refresh** (daily)

---

## Quick Dashboard Layout

```
┌──────────────────────────────────────────────────────────────┐
│  Customer Purchase Survey Analytics                           │
├──────────┬───────────┬──────────────┬──────────┬─────────────┤
│ Responses│Avg Spend  │ High Intent% │Drop-off% │ Avg Rating  │
│   248    │ Rs 2,432  │   30.5%      │  55.0%   │   3.8 / 5   │
├──────────┴───┬────────┴──────────────┴──────────┴────────────┤
│              │                                                │
│  Age vs      │          Platform Preference (Pie)            │
│  Avg Spend   │   Amazon 38% | Flipkart 28% | Meesho 14%     │
│  (H-Bar)     │                                                │
│              │                                                │
├──────────────┼────────────────────────────────────────────────┤
│              │                                                │
│  Decision    │     Ad Influence (Donut)                       │
│  Factors     │   Social 35% | WOM 20% | Influencer 20%       │
│  (H-Bar)     │                                                │
├──────────────┴────────────────────────────────────────────────┤
│                                                               │
│  Drop-off Reasons (Horizontal Bar)                            │
│  High price ████████  Extra charges █████  Just browsing ███ │
└───────────────────────────────────────────────────────────────┘
```

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| `processed_responses.xlsx` missing | Run `python elt/generate_sample_data.py` |
| Rating column shows 0 | Ensure `experience_rating_num` data type = Decimal in Power BI |
| Donut chart empty | Check column has data; use `ad_influence_type` not `ad_influence` |
| Can't refresh live data | Run `python elt/pipeline.py` first, then Refresh in Power BI |
| Theme not applying | Apply BEFORE building visuals |
