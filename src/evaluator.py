import pandas as pd
from risk_model import load_rules, calculate_risk, classify_risk
from ai_agent import generate_risk_explanation

def evaluate():

    df = pd.read_csv("data/responses.csv")

    rules = load_rules()

    results = []

    for _, row in df.iterrows():

        score = calculate_risk(row, rules)
        level = classify_risk(score)

        explanation = generate_risk_explanation(
            row["project_name"],
            score,
            level
        )

        results.append({
            "email": row["email"],
            "project": row["project_name"],
            "pm": row["pm"],
            "score": score,
            "risk_level": level,
            "explanation": explanation
        })

    return results