# 📊 Smart Business Analytics Dashboard

An interactive Business Intelligence Dashboard built using **Streamlit, FastAPI, Pandas, Scikit-Learn, Matplotlib, and Seaborn** that enables organizations to perform data analysis, forecasting, anomaly detection, and generate AI-powered business insights from uploaded datasets.

---

## 🚀 Features

### 📁 Dynamic Dataset Upload

* Upload CSV or Excel datasets
* Automatic data loading and preprocessing
* Works with different business datasets

### 📌 Smart Filtering

* Dynamic categorical filtering
* Interactive sidebar controls
* Real-time dataset updates

### 📊 Business Analytics

* Total Rows
* Total Columns
* Missing Values Analysis
* Data Quality Score
* Statistical KPI Monitoring

### 📈 Interactive Visualizations

* Histogram
* Line Chart
* Bar Chart
* Correlation Heatmap

### 🚨 Outlier Detection

* Automatic anomaly detection using IQR methodology
* Highlights unusual business behavior
* Supports risk identification

### 🤖 Machine Learning Prediction

* Sales prediction using Linear Regression
* Quantity-based forecasting
* Interactive prediction interface

### 🚀 Sales Forecasting

* Future sales forecasting
* Trend analysis
* Forecast visualization graph

### 🧠 AI Generated Insights

* Automated business insights
* Trend detection
* Data quality assessment
* Category analysis
* Outlier awareness

### 📄 Executive PDF Reports

* One-click report generation
* KPI summary
* AI insights
* Forecasting summary
* Visualization export

### ⚡ FastAPI Integration

* Backend REST API support
* Analytics endpoints
* Scalable architecture

---

## 🛠️ Tech Stack

### Frontend

* Streamlit

### Backend

* FastAPI
* Uvicorn

### Data Processing

* Pandas
* NumPy

### Machine Learning

* Scikit-Learn

### Visualization

* Matplotlib
* Seaborn

### Reporting

* ReportLab

---

## 📂 Project Structure

```text
Smart-Business-Analytics-Dashboard/

│
├── app.py
├── api.py
├── requirements.txt
│
├── services/
│   ├── forecasting.py
│   ├── insights.py
│   └── outliers.py
│
├── screenshots/
│   ├── dashboard_overview.png
│   ├── correlation_heatmap.png
│   ├── ai_insights.png
│   ├── outlier_detection.png
│   ├── forecasting_prediction.png
│   └── fastapi_api.png
│
└── README.md
```

---

## 📸 Screenshots

### Dashboard Overview

Add:

```text
screenshots/dashboard_overview.png
```

---

### Correlation Heatmap

Add:

```text
screenshots/correlation_heatmap.png
```

---

### AI Insights

Add:

```text
screenshots/ai_insights.png
```

---

### Outlier Detection

Add:

```text
screenshots/outlier_detection.png
```

---

### Forecasting & Prediction

Add:

```text
screenshots/forecasting_prediction.png
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/Smart-Business-Analytics-Dashboard.git

cd Smart-Business-Analytics-Dashboard
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Streamlit Dashboard

```bash
streamlit run app.py
```

---

## ▶️ Run FastAPI Backend

```bash
uvicorn api:app --reload
```

---

## 🌐 API Documentation

After starting FastAPI:

```text
http://127.0.0.1:8000/docs
```

Swagger UI will be available for testing endpoints.

---

## 📊 Sample Dataset

The dashboard was tested using a retail business dataset containing:

* 1000 Records
* 18 Business Features
* Sales Data
* Profit Analysis
* Shipping Metrics
* Product Categories
* Regional Information

---

## 🔮 Future Enhancements

* Authentication System
* Database Integration
* Real-Time Analytics
* Cloud Deployment
* Advanced Forecasting Models
* Generative AI Recommendations
* Interactive KPI Dashboards

---

## 👨‍💻 Author

Sai Raghuveer Reddy

AI/ML Engineering Student

Passionate about Machine Learning, Business Analytics, Data Science, and Intelligent Systems.
