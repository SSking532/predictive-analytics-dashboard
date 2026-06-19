import numpy as np
from sklearn.linear_model import LinearRegression

def train_model(df):
    X = np.arange(len(df)).reshape(-1, 1)
    y = df["Sales"]

    model = LinearRegression()
    model.fit(X, y)

    return model


def predict_future(model, periods, data_length):
    future_x = np.arange(
        data_length,
        data_length + periods
    ).reshape(-1, 1)

    predictions = model.predict(future_x)

    return predictions