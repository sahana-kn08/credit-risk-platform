import sqlite3
import pandas as pd

from query_runner import run_query
from prompt_templates import PROMPTS


def create_database():

    conn = sqlite3.connect("credit_risk.db")

    df = pd.read_csv("data/application_train.csv")

    df.to_sql(
        "application_train",
        conn,
        if_exists="replace",
        index=False
    )

    conn.close()


create_database()

while True:

    question = input("\nAsk a question (or type exit): ")

    if question.lower() == "exit":
        break

    if "total customers" in question.lower():
        sql = PROMPTS["total_customers"]

    elif "average credit" in question.lower():
        sql = PROMPTS["average_credit"]

    elif "average income" in question.lower():
        sql = PROMPTS["average_income"]

    elif "non default customers" in question.lower():
        sql = PROMPTS["non_default_count"]

    elif "default customers" in question.lower():
        sql = PROMPTS["default_count"]

    else:
        print("Unsupported query")
        continue

    print("\nGenerated SQL:")
    print(sql)

    result = run_query(sql)

    print("\nResult:")
    print(result)