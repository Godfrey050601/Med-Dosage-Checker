

# Medicine Recommendation & Dosage Checker

> **Education & demo only — not medical advice. Always consult a licensed professional.**

A Flask web app that suggests medicines for common conditions, shows adult dosage ranges (from a small offline dataset), and checks a limited set of drug–drug interactions.

## Features
- Recommend medicines by condition
- Adult dosage guidance (approximate, educational)
- Interaction warnings from a small offline CSV
- Web UI + JSON API endpoint

## Tech Stack
- Python, Flask
- Pandas (CSV data layer)
- Bootstrap 5 (UI)

## Project Structure
```
app/
  app.py
  data/
    conditions.csv
    dosages.csv
    interactions.csv
  templates/
    base.html
    index.html
    results.html
  static/
    styles.css
poster/
  Poster_Template.pptx
tests/
  test_basic.py
README.md
requirements.txt
```

## Quickstart
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cd app
python app.py
# Open http://127.0.0.1:5000
```

## API Usage
`POST /api/check`
```json
{
  "condition": "Hypertension",
  "current_meds": ["Metformin", "Warfarin"]
}
```
**Response (truncated):**
```json
{
  "condition": "Hypertension",
  "recommendations": [{"condition":"Hypertension","med_name":"Lisinopril","atc_code":"C09AA03"}, ...],
  "dosages": [{"med_name":"Lisinopril","adult_min_dose":10,"adult_max_dose":40, ...}],
  "interactions": [{"pair":"Paracetamol + Warfarin","severity":"Moderate","description":"..."}],
  "disclaimer": "This tool is for education/demo only..."
}
```

## Data Sources (planned)
- OpenFDA (drug labels), WHO ATC/DDD Index  
- In this starter, CSVs are **manual approximations** for demo only.

## Disclaimer
This repository is **not** a medical device and provides no clinical guidance.
Do not use to diagnose, treat, or make medical decisions.
=======
# Med-Dosage-Checker
Medicine Recommendation &amp; Dosage Checker (education/demo only) :Flask app with offline CSVs + optional OpenFDA/WHO integration.
>>>>>>> da9c81ec9049e5b1f21c8595845cf0d5d675148a
=======
# 🩺 Med-Dosage-Checker

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.x-green.svg)](https://flask.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![OpenFDA](https://img.shields.io/badge/Data-OpenFDA-orange.svg)](https://open.fda.gov/)

**Medicine Recommendation & Dosage Checker** — An educational Flask web app that:
- Suggests medicines based on conditions (offline CSV database included)
- Checks for drug–drug interactions
- Provides recommended dosage ranges (for demo purposes only)
- Can optionally integrate with OpenFDA / WHO ATC APIs

⚠️ **Disclaimer:** This project is for educational and demonstration purposes only. It is **NOT** medical advice. Always consult a qualified healthcare professional before taking any medication.

---

## 📂 Project Structure
>>>>>>> 82c64b0b23765fc8be5497b2bb32fa44459e1c8c
