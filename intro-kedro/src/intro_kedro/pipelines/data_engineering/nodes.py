"""
This is a boilerplate pipeline 'data_engineering'
generated using Kedro 0.19.14
"""
from pandas import DataFrame
from sklearn.model_selection import train_test_split

def split_data(data: DataFrame):
    # Split into features (X) and target (y)
    X = data.drop("species", axis=1)
    y = data["species"]

    # Train-test split
    train_x, test_x, train_y, test_y = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    return {
        "train_x": train_x,
        "train_y": train_y,
        "test_x": test_x,
        "test_y": test_y
    }
