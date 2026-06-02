import pandas as pd
import os

def load_data():
    train_path = os.path.join("data", "application_train.csv")
    test_path = os.path.join("data", "application_test.csv")

    train_df = pd.read_csv(train_path)
    test_df = pd.read_csv(test_path)

    return train_df, test_df

if __name__ == "__main__":
    train_df, test_df = load_data()

    print("Train Shape:", train_df.shape)
    print("Test Shape:", test_df.shape)

    print("\nColumns:")
    print(train_df.columns[:10])