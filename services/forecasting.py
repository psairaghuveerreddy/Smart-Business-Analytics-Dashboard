import numpy as np
from sklearn.linear_model import LinearRegression
import pandas as pd


def generate_forecast(
    sales_series,
    forecast_days
):

    X_forecast = np.arange(
        len(sales_series)
    ).reshape(-1, 1)

    y_forecast = sales_series.values

    model = LinearRegression()

    model.fit(
        X_forecast,
        y_forecast
    )

    future_x = np.arange(
        len(sales_series),
        len(sales_series) + forecast_days
    ).reshape(-1, 1)

    predictions = model.predict(
        future_x
    )

    forecast_df = pd.DataFrame({

        "Future Day":
        range(
            1,
            forecast_days + 1
        ),

        "Predicted Sales":
        predictions

    })

    return forecast_df