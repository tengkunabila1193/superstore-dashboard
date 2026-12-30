# Step 5: Quantitative Modelling (Sales Forecasting)

import sqlite3
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error
from statsmodels.tsa.holtwinters import ExponentialSmoothing


def run_forecast(db_path: str = "superstore.db", save_csv: bool = False) -> dict:
    # 1. Retrieve data from SQLite3
    conn = sqlite3.connect(db_path)
    df = pd.read_sql_query("SELECT order_date, sales FROM sales", conn)
    conn.close()

    # 2. Prepare monthly sales data
    df["order_date"] = pd.to_datetime(df["order_date"])
    monthly_sales = df.set_index("order_date")["sales"].resample("MS").sum()

    # 3. Split training and testing data
    train = monthly_sales.loc["2015":"2017"]
    test = monthly_sales.loc["2018"]

    # 4. Develop baseline forecasting model
    baseline_pred = train.iloc[-12:].copy()
    baseline_pred.index = test.index

    # 5. Develop Holt-Winters forecasting model
    model = ExponentialSmoothing(
        train,
        trend="add",
        seasonal="add",
        seasonal_periods=12,
    )
    fitted_model = model.fit()
    hw_pred = fitted_model.forecast(len(test))
    hw_pred.index = test.index

    # 6. Evaluate forecasting accuracy (MAE and RMSE)
    baseline_mae = mean_absolute_error(test, baseline_pred)
    baseline_rmse = float(np.sqrt(mean_squared_error(test, baseline_pred)))
    hw_mae = mean_absolute_error(test, hw_pred)
    hw_rmse = float(np.sqrt(mean_squared_error(test, hw_pred)))

    # 7. Compare forecasting models
    comparison = pd.DataFrame({
        "Model": ["Seasonal Naive", "Holt-Winters"],
        "MAE": [baseline_mae, hw_mae],
        "RMSE": [baseline_rmse, hw_rmse],
    })

    # 8. Select the better model
    if hw_rmse < baseline_rmse:
        best_model = "Holt-Winters"
    else:
        best_model = "Seasonal Naive"

    # 9. Forecast the next three months
    if best_model == "Holt-Winters":
        final_model = ExponentialSmoothing(
            monthly_sales,
            trend="add",
            seasonal="add",
            seasonal_periods=12,
        ).fit()
        future_forecast = final_model.forecast(3)
    else:
        future_dates = pd.date_range(
            start=monthly_sales.index[-1] + pd.offsets.MonthBegin(1),
            periods=3,
            freq="MS",
        )
        future_forecast = pd.Series(
            monthly_sales.iloc[-12:-9].values,
            index=future_dates,
        )

    # 10. Save forecasting results (only when requested)
    forecast_results = pd.DataFrame({
        "Month": future_forecast.index,
        "Forecasted_Sales": future_forecast.values,
    })
    if save_csv:
        comparison.to_csv("model_comparison.csv", index=False)
        forecast_results.to_csv("sales_forecast.csv", index=False)

    return {
        "monthly_sales": monthly_sales,
        "train": train,
        "test": test,
        "baseline_pred": baseline_pred,
        "hw_pred": hw_pred,
        "comparison": comparison,
        "best_model": best_model,
        "baseline_mae": baseline_mae,
        "baseline_rmse": baseline_rmse,
        "hw_mae": hw_mae,
        "hw_rmse": hw_rmse,
        "future_forecast": future_forecast,
        "forecast_results": forecast_results,
    }


if __name__ == "__main__":
    results = run_forecast(save_csv=True)
    print("\nModel Performance Comparison:")
    print(results["comparison"].round(2))
    print("\nSelected Forecasting Model:")
    print(results["best_model"])
    print("\nForecast for the Next Three Months:")
    print(results["future_forecast"].round(2))
    print("\nForecasting results saved successfully.")
