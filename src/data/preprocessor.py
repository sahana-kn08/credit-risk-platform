import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import LabelEncoder


def preprocess_data(df):

    df = df.copy()

    # Remove ID column
    if "SK_ID_CURR" in df.columns:
        df.drop("SK_ID_CURR", axis=1, inplace=True)

    # Encode categorical columns
    categorical_cols = df.select_dtypes(include=["object"]).columns

    for col in categorical_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col].astype(str))

    # Fill missing values
    imputer = SimpleImputer(strategy="median")
    df[:] = imputer.fit_transform(df)

    return df