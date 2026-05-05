# Customer Purchase Survey Analytics System

## Overview
A complete end-to-end analytics solution for customer purchase surveys, integrating Google Forms, Google Sheets, Python-based ELT, and Power BI dashboards.

---

## Features
- Collects survey responses via Google Forms
- Stores data in Google Sheets
- Automated ELT pipeline (Extract, Load, Transform) using Python
- Generates clean, enriched Excel files for analytics
- Ready-to-use Power BI dashboard templates

---

## Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/sonukumar810/Customer-Survey-Analytics-System.git
cd Customer-Survey-Analytics-System
```

### 2. Set Up Google Form & Sheet
- Open the provided Google Form or create your own
- Link the form to a new Google Sheet (see SETUP_GUIDE.md)

### 3. Configure Google Cloud Service Account
- Enable Google Sheets API in Google Cloud
- Create a service account and download `credentials.json`
- Place `credentials.json` in the `elt/` folder
- Share your Google Sheet with the service account email

### 4. Install Python Dependencies
```bash
pip install -r elt/requirements.txt
```

### 5. Run the ELT Pipeline
- **Demo data:**
  ```bash
  python elt/generate_sample_data.py
  ```
- **Live data:**
  ```bash
  python elt/pipeline.py
  ```

### 6. Open Power BI Dashboard
- Open Power BI Desktop
- Load `data/processed_responses.xlsx` as your data source
- Follow the dashboard guide in `POWERBI_GUIDE.md`

---

## Project Structure
```
DAP/
├── index.html                  # Landing page (open in browser)
├── style.css                   # Styles
├── app.js                      # Survey button logic
├── elt/
│   ├── config.py               # Settings (Sheet ID, column map)
│   ├── extract.py              # Google Sheets API extraction
│   ├── load.py                 # Save to Excel
│   ├── transform.py            # Clean + derive KPI fields
│   ├── pipeline.py             # Orchestrator (run this)
│   ├── generate_sample_data.py # Demo data generator
│   ├── run_pipeline.bat        # Double-click to run (Windows)
│   ├── requirements.txt        # Python packages
│   └── credentials.json        # [YOU ADD THIS] Service account key
├── data/
│   ├── sample_data.xlsx        # Generated synthetic data
│   └── processed_responses.xlsx# Power BI input file
├── SETUP_GUIDE.md              # Setup instructions
└── POWERBI_GUIDE.md            # Power BI dashboard guide
```

---

## Documentation
- **SETUP_GUIDE.md** — Step-by-step setup for Google Forms, Sheets, API, and ELT pipeline
- **POWERBI_GUIDE.md** — Detailed instructions for building the Power BI dashboard

---

## Troubleshooting
| Issue | Fix |
|-------|-----|
| `credentials.json not found` | Download service account key → place in `elt/` folder |
| `403 Access Denied` | Share the Google Sheet with the service account email |
| `No data found in sheet` | Make sure the sheet has at least one response |
| `UnicodeEncodeError` on Windows | Run with: `$env:PYTHONIOENCODING="utf-8"` before pipeline |
| Module not found | Run: `pip install -r elt/requirements.txt` |
| `processed_responses.xlsx` missing | Run the ELT pipeline to generate output |

---

## License
MIT License
