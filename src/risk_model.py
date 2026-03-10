import json

def load_rules(path="data/questions.json"):
    with open(path) as f:
        return json.load(f)


def calculate_risk(row, rules):

    score = 0

    for key in rules:

        answer = row.get(key)

        if answer in rules[key]:
            score += rules[key][answer]

    return score


def classify_risk(score):

    if score <= 10:
        return "LOW"

    elif score <= 20:
        return "MEDIUM"

    else:
        return "HIGH"