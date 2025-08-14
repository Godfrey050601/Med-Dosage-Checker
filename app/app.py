from flask import Flask, render_template, request, jsonify
import pandas as pd
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
DATA_DIR = APP_DIR / "data"

conditions_df = pd.read_csv(DATA_DIR / "conditions.csv")
dosages_df = pd.read_csv(DATA_DIR / "dosages.csv")
interactions_df = pd.read_csv(DATA_DIR / "interactions.csv")

app = Flask(__name__)

DISCLAIMER = (
    "This tool is for education/demo only and is not medical advice. "
    "Always consult a licensed medical professional for diagnosis and treatment."
)

def get_recommendations(condition):
    recs = conditions_df[conditions_df['condition'].str.lower() == condition.lower()]
    return recs.to_dict(orient='records')

def get_dosages(med_list):
    d = dosages_df[dosages_df['med_name'].str.lower().isin([m.lower() for m in med_list])]
    return d.to_dict(orient='records')

def check_interactions(current_meds):
    results = []
    meds_lower = [m.strip().lower() for m in current_meds]
    for _, row in interactions_df.iterrows():
        a, b = row['med_a'].lower(), row['med_b'].lower()
        if (a in meds_lower and b in meds_lower) or (b in meds_lower and a in meds_lower):
            results.append({
                'pair': f"{row['med_a']} + {row['med_b']}",
                'severity': row['severity'],
                'description': row['description']
            })
    return results

@app.route('/', methods=['GET'])
def index():
    conditions = sorted(conditions_df['condition'].unique())
    return render_template('index.html', conditions=conditions, disclaimer=DISCLAIMER)

@app.route('/check', methods=['POST'])
def check():
    condition = request.form.get('condition', '')
    age = request.form.get('age', '')
    weight = request.form.get('weight', '')
    gender = request.form.get('gender', '')
    current_meds_raw = request.form.get('current_meds', '')
    current_meds = [m.strip() for m in current_meds_raw.split(',') if m.strip()]

    recs = get_recommendations(condition)
    meds = [r['med_name'] for r in recs]
    dosage_info = get_dosages(meds)
    interactions = check_interactions(current_meds + meds)

    return render_template(
        'results.html',
        condition=condition,
        age=age, weight=weight, gender=gender,
        recommendations=recs, dosages=dosage_info,
        interactions=interactions,
        current_meds=current_meds,
        disclaimer=DISCLAIMER
    )

@app.route('/api/check', methods=['POST'])
def api_check():
    data = request.get_json(force=True)
    condition = data.get('condition', '')
    current_meds = data.get('current_meds', [])
    recs = get_recommendations(condition)
    meds = [r['med_name'] for r in recs]
    dosage_info = get_dosages(meds)
    interactions = check_interactions([m for m in current_meds] + meds)
    return jsonify({
        'condition': condition,
        'recommendations': recs,
        'dosages': dosage_info,
        'interactions': interactions,
        'disclaimer': DISCLAIMER
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
