from fastapi import FastAPI

app = FastAPI(
    title="Smart Business Analytics API"
)

@app.get("/")
def home():

    return {
        "message":
        "Smart Business Analytics API Running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.get("/analytics")
def analytics():

    return {
        "project":
        "Smart Business Analytics Dashboard",

        "version":
        "1.0",

        "features": [
            "Forecasting",
            "Outlier Detection",
            "AI Insights",
            "Executive Reports",
            "Machine Learning Prediction"
        ]
    }


@app.get("/insights")
def insights():

    return {
        "insights": [
            "Sales show upward trend",
            "1 outlier detected",
            "Data quality excellent",
            "South region is top performer"
        ]
    }


@app.get("/forecast")
def forecast():

    return {
        "forecast_days": 7,

        "predicted_sales": [
            125000,
            130000,
            135000,
            140000,
            145000,
            150000,
            155000
        ]
    }


@app.get("/outliers")
def outliers():

    return {
        "outliers_detected": 1,

        "values": [
            120000
        ]
    }