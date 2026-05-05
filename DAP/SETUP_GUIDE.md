# SETUP GUIDE — Customer Purchase Survey Analytics System

## Overview

This guide walks you through the complete setup in 5 steps:
1. Verify the Google Form is working
2. Link Google Form to Google Sheets
3. Create a Google Cloud service account (for ELT)
4. Run the ELT pipeline
5. Connect to Power BI

---

## Step 1 — Open the Google Form

Click or share this link:
```
https://docs.google.com/forms/d/e/1FAIpQLSc-cTcq0PpbDJlSaT_MWhrh598eKOp_r0fKrromBfIrwkmr-Q/viewform?usp=publish-editor
```

Or simply open `index.html` in a browser and click **Fill Survey**.

---

## Step 2 — Link Google Form to Google Sheets

1. Open the Google Form in your browser (sign in with your Google account)
2. Click the **Responses** tab at the top
3. Click the green **Sheets icon** (or click "Link to Sheets")
4. Choose **Create a new spreadsheet** → name it `Survey Responses`
5. Click **Create**

> The Sheet will now automatically capture every form submission.

---

## Step 3 — Get Your Google Sheet ID

From the spreadsheet URL:
```
https://docs.google.com/spreadsheets/d/  [YOUR_SHEET_ID]  /edit
```

Copy the `YOUR_SHEET_ID` part and paste it into `elt/config.py`:
```python
GOOGLE_SHEET_ID = "paste_your_sheet_id_here"
```

---

## Step 4 — Create Google Cloud Service Account (for API access)

### 4a. Enable Sheets API
1. Go to [console.cloud.google.com](https://console.cloud.google.com)
2. Create a new project (e.g., "Survey Analytics")
3. Navigate to **APIs & Services → Library**
4. Search for **Google Sheets API** and click **Enable**

### 4b. Create Service Account
1. Go to **APIs & Services → Credentials**
2. Click **+ CREATE CREDENTIALS → Service Account**
3. Name it `survey-pipeline` → click **Create and Continue** → **Done**
4. Click the service account email → go to **Keys** tab
5. **Add Key → Create new key → JSON** → Download the file
6. Rename the downloaded file to `credentials.json`
7. Place it inside the `elt/` folder

### 4c. Share the Sheet with the Service Account
1. Open your Google Sheet
2. Click **Share**
3. Paste the service account email (looks like `survey-pipeline@project.iam.gserviceaccount.com`)
4. Give it **Viewer** access
5. Click **Send**

---

## Step 5 — Run the ELT Pipeline

### Option A: Quick demo (no Google account needed)
```bash
cd C:\Users\vaibh\OneDrive\Desktop\dap
python elt/generate_sample_data.py
```
This generates 200 synthetic rows in `data/processed_responses.xlsx`.

### Option B: Live data from Google Sheets
1. Complete Steps 3 & 4 above
2. Double-click `elt/run_pipeline.bat`  
   — OR run from terminal:
```bash
cd C:\Users\vaibh\OneDrive\Desktop\dap
python elt/pipeline.py
```

### Option C: Force full refresh (re-download everything)
```bash
python elt/pipeline.py --full
```

---

## Output Files

| File | Description |
|------|-------------|
| `data/sample_data.xlsx` | 200 synthetic raw responses |
| `data/raw_responses.xlsx` | Raw data from Google Sheets |
| `data/processed_responses.xlsx` | Cleaned + enriched → **use this in Power BI** |

---

## Folder Structure

```
dap/
├── index.html                  ← Landing page (open in browser)
├── style.css                   ← Styles
├── app.js                      ← Survey button logic
├── elt/
│   ├── config.py               ← Settings (Sheet ID, column map)
│   ├── extract.py              ← Google Sheets API extraction
│   ├── load.py                 ← Save to Excel
│   ├── transform.py            ← Clean + derive KPI fields
│   ├── pipeline.py             ← Orchestrator (run this)
│   ├── generate_sample_data.py ← Demo data generator
│   ├── run_pipeline.bat        ← Double-click to run (Windows)
│   ├── requirements.txt        ← Python packages
│   └── credentials.json        ← [YOU ADD THIS] Service account key
├── data/
│   ├── sample_data.xlsx        ← Generated synthetic data
│   └── processed_responses.xlsx← Power BI input file
├── SETUP_GUIDE.md              ← This file
└── POWERBI_GUIDE.md            ← Power BI dashboard guide
```

---

## Troubleshooting

| Error | Fix |
|-------|-----|
| `credentials.json not found` | Download service account key → place in `elt/` folder |
| `403 Access Denied` | Share the Google Sheet with the service account email |
| `No data found in sheet` | Make sure the sheet has at least one response |
| `UnicodeEncodeError` on Windows | Run with: `$env:PYTHONIOENCODING="utf-8"` before pipeline |
| Module not found | Run: `pip install -r elt/requirements.txt` |
