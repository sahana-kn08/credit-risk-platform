PROMPTS = {

    "total_customers":
        "SELECT COUNT(*) FROM application_train",

    "average_credit":
        "SELECT AVG(AMT_CREDIT) FROM application_train",

    "average_income":
        "SELECT AVG(AMT_INCOME_TOTAL) FROM application_train",

    "default_count":
        "SELECT COUNT(*) FROM application_train WHERE TARGET = 1",

    "non_default_count":
        "SELECT COUNT(*) FROM application_train WHERE TARGET = 0",

    "default_rate":
        """
        SELECT ROUND(
        (COUNT(CASE WHEN TARGET = 1 THEN 1 END) * 100.0)
        / COUNT(*),
        2
        ) AS DEFAULT_RATE
        FROM application_train
        """
}