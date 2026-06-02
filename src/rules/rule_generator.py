import pandas as pd

def generate_rules(df):

    rules = []

    if df["AMT_INCOME_TOTAL"].mean() < 150000:
        rules.append(
            "Customers with lower income tend to have higher default risk."
        )

    if df["AMT_CREDIT"].mean() > 500000:
        rules.append(
            "Higher credit amounts require additional risk assessment."
        )

    return rules


if __name__ == "__main__":

    df = pd.read_csv(
        "data/application_train.csv"
    )

    rules = generate_rules(df)

    print("\nDerived Business Rules\n")

    for i, rule in enumerate(rules, start=1):
        print(f"Rule {i}: {rule}")