from src.evaluator import evaluate

def main():

    results = evaluate()

    for r in results:

        print("------ Project Report ------")
        print("Project:", r["project"])
        print("PM:", r["pm"])
        print("Score:", r["score"])
        print("Risk Level:", r["risk_level"])
        print()

if __name__ == "__main__":
    main()