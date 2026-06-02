import pandas as pd

def load_csv(path):
    return pd.read_csv(path)


def get_shape(df):
    return df.shape