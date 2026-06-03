import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import requests
from datetime import datetime
from sklearn.linear_model import LinearRegression
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image
)
from services.outliers import detect_outliers
from services.forecasting import generate_forecast
from services.insights import generate_insights

from reportlab.lib.styles import getSampleStyleSheet

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Smart Business Analytics Dashboard",
    layout="wide"
)

# ==================================================
# TITLE
# ==================================================

st.title("📊 Smart Business Analytics Dashboard")

st.write("Upload your business dataset for analysis.")

# ==================================================
# FILE UPLOAD
# ==================================================

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv", "xlsx"]
)

# ==================================================
# REPORT 
# ==================================================

def generate_pdf_report(
    total_rows,
    total_columns,
    missing_values,
    selected_column,
    average_value,
    max_value,
    min_value,
    total_value,
    quality_score,
    insights,
    outliers_count,
    forecast_days
):
    
    def add_page_border(
        canvas,
        doc
    ):

        canvas.saveState()

        canvas.rect(
            20,
            20,
            555,
            800
        )

        canvas.restoreState()

    pdf = SimpleDocTemplate(
        "Executive_Report.pdf"
    )

    styles = getSampleStyleSheet()

    content = []

    # =========================================
    # TITLE
    # =========================================

    content.append(
        Paragraph(
            "Smart Business Analytics Report",
            styles["Title"]
        )
    )

    content.append(
        Paragraph(
            f"Generated On: {datetime.now()}",
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 20)
    )

    # =========================================
    # EXECUTIVE SUMMARY
    # =========================================

    content.append(
        Paragraph(
            "Executive Summary",
            styles["Heading1"]
        )
    )

    content.append(
        Paragraph(
            f"""
            Dataset contains {total_rows} records with
            {total_columns} features.
            Data quality score is {quality_score:.2f}%.
            A total of {outliers_count} outliers were detected.
            Forecasting and AI-driven insights have been
            generated to support business decisions.
            """,
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 15)
    )

    # =========================================
    # KPI SUMMARY
    # =========================================

    content.append(
        Paragraph(
            "KPI Summary",
            styles["Heading1"]
        )
    )

    content.append(
        Paragraph(
            f"Total Rows: {total_rows}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Total Columns: {total_columns}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Missing Values: {missing_values}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Average {selected_column}: {average_value:.2f}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Maximum {selected_column}: {max_value}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Minimum {selected_column}: {min_value}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Total {selected_column}: {total_value:.2f}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Data Quality Score: {quality_score:.2f}%",
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 15)
    )

    # =========================================
    # AI INSIGHTS
    # =========================================

    content.append(
        Paragraph(
            "AI Generated Insights",
            styles["Heading1"]
        )
    )

    for insight in insights:

        content.append(
            Paragraph(
                insight,
                styles["BodyText"]
            )
        )

    content.append(
        Spacer(1, 15)
    )

    # =========================================
    # OUTLIERS
    # =========================================

    content.append(
        Paragraph(
            "Outlier Analysis",
            styles["Heading1"]
        )
    )

    content.append(
        Paragraph(
            f"Outliers Detected: {outliers_count}",
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 15)
    )

    # =========================================
    # FORECAST
    # =========================================

    content.append(
        Paragraph(
            "Forecast Summary",
            styles["Heading1"]
        )
    )

    content.append(
        Paragraph(
            f"Forecast Days: {forecast_days}",
            styles["BodyText"]
        )
    )

    try:

        content.append(
            Paragraph(
                "Forecast Trend",
                styles["Heading1"]
            )
        )

        content.append(
            Image(
                "forecast.png",
                width=400,
                height=250
            )
        )

    except:
        pass

    content.append(
        Spacer(1, 15)
    )

    # =========================================
    # HISTOGRAM IMAGE
    # =========================================

    try:

        content.append(
            Paragraph(
                "Histogram",
                styles["Heading1"]
            )
        )

        content.append(
            Image(
                "histogram.png",
                width=400,
                height=250
            )
        )

    except:
        pass

    # =========================================
    # HEATMAP IMAGE
    # =========================================

    try:

        content.append(
            Paragraph(
                "Correlation Heatmap",
                styles["Heading1"]
            )
        )

        content.append(
            Image(
                "heatmap.png",
                width=400,
                height=250
            )
        )

    except:
        pass

    # =========================================
    # RECOMMENDATIONS
    # =========================================

    content.append(
        Paragraph(
            "Recommendations",
            styles["Heading1"]
        )
    )

    content.append(
        Paragraph(
            "Monitor unusual business activity detected through outlier analysis.",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            "Leverage forecasting outputs for future planning.",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            "Track KPIs regularly to improve decision making.",
            styles["BodyText"]
        )
    )

    content.append(
    Spacer(1, 20)
    )

    content.append(
        Paragraph(
            "Generated by Smart Business Analytics Dashboard",
            styles["Italic"]
        )
    )

    pdf.build(
    content,
    onFirstPage=add_page_border,
    onLaterPages=add_page_border
    )   

    return "Executive_Report.pdf"

# ==================================================
# MAIN APP
# ==================================================

if uploaded_file is not None:

    # ==================================================
    # READ CSV
    # ==================================================

    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)

    elif uploaded_file.name.endswith(".xlsx"):
        df = pd.read_excel(uploaded_file)

    
    # ==================================================
    # AUTO NUMERIC DETECTION
    # ==================================================

    numeric_cols = [
        "Sales",
        "Profit",
        "Discount",
        "Shipping Cost"
    ]

    for col in numeric_cols:

        if col in df.columns:

            df[col] = (
                df[col]
                .astype(str)
                .str.replace(",", ".", regex=False)
            )

            df[col] = pd.to_numeric(
                df[col],
                errors="coerce"
            )
                
    # ==================================================
    # BACKEND API TEST
    # ==================================================

    st.subheader("🔗 Backend API Test")

    if st.button("Connect FastAPI"):

        try:
            response = requests.get(
                "http://127.0.0.1:8000/analytics"
            )
            st.json(response.json())

        except:
            st.error(
                "FastAPI server is not running."
            )

        st.json(
            response.json()
        )

    # ==================================================
    # SIDEBAR FILTERS
    # ==================================================

    st.sidebar.header("📌 Filters")

    categorical_columns = []

    for col in df.select_dtypes(
        include=["object"]
    ).columns:

        if 2 <= df[col].nunique() <= 50:

            categorical_columns.append(col)

    if len(categorical_columns) > 0:

        selected_category = st.sidebar.selectbox(
            "Select Category Column",
            categorical_columns
        )

        category_values = df[selected_category].unique()

        selected_value = st.sidebar.selectbox(
            "Select Value",
            category_values
        )

        filtered_df = df[
            df[selected_category] == selected_value
        ]

        filtered_df = filtered_df.dropna()

        st.sidebar.write(
            f"Filtered Rows: {len(filtered_df)}"
        )

    else:

        filtered_df = df

    # ==================================================
    # SUCCESS MESSAGE
    # ==================================================

    st.success("Dataset uploaded successfully 🚀")

    # ==================================================
    # KPI SECTION
    # ==================================================

    total_rows = filtered_df.shape[0]
    total_columns = filtered_df.shape[1]
    missing_values = filtered_df.isnull().sum().sum()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Rows", total_rows)
    col2.metric("Total Columns", total_columns)
    col3.metric("Missing Values", missing_values)

    # ==================================================
    # DATA PREVIEW
    # ==================================================

    st.subheader("📄 Dataset Preview")

    st.dataframe(filtered_df.head())

    # ==================================================
    # COLUMN SELECTION
    # ==================================================

    numeric_columns = filtered_df.select_dtypes(include=['number']).columns
    filtered_df = filtered_df.copy()

    st.subheader("📈 Data Visualization")

    selected_column = st.selectbox(
        "Select Numeric Column",
        numeric_columns
    )

    # ==================================================
    # CHART TYPE SELECTION
    # ==================================================

    chart_type = st.selectbox(
        "Select Chart Type",
        ["Histogram", "Line Chart", "Bar Chart"]
    )

    # ==================================================
    # CHART VISUALIZATION
    # ==================================================

    fig, ax = plt.subplots()

    if chart_type == "Histogram":

        ax.hist(filtered_df[selected_column], bins=20)

        ax.set_title(f"Distribution of {selected_column}")

        fig.savefig("histogram.png")

    elif chart_type == "Line Chart":

        ax.plot(filtered_df[selected_column])

        ax.set_title(f"{selected_column} Trend")

        fig.savefig("line_chart.png")

    elif chart_type == "Bar Chart":

        value_counts = filtered_df[selected_column].value_counts().head(10)

        ax.bar(value_counts.index.astype(str), value_counts.values)

        ax.set_title(f"{selected_column} Frequency")

        fig.savefig("bar_chart.png")

    st.pyplot(fig)
   
    plt.close(fig)


    # ==================================================
    # CORRELATION HEATMAP
    # ==================================================

    st.subheader("🔥 Correlation Heatmap")

    correlation_matrix = filtered_df.corr(numeric_only=True)

    fig2, ax2 = plt.subplots(figsize=(8, 5))

    sns.heatmap(
        correlation_matrix,
        annot=True,
        cmap="Blues",
        ax=ax2
    )

    fig2.savefig("heatmap.png")
    st.pyplot(fig2)
    plt.close(fig2)

    # ==================================================
    # BUSINESS INSIGHTS
    # ==================================================

    st.subheader("📌 Business Insights")

    average_value = filtered_df[selected_column].mean()
    max_value = filtered_df[selected_column].max()
    min_value = filtered_df[selected_column].min()
    total_value = filtered_df[selected_column].sum()

    insight_col1, insight_col2 = st.columns(2)

    insight_col1.info(f"📊 Average {selected_column}: {average_value:.2f}")

    insight_col1.success(f"📈 Maximum {selected_column}: {max_value}")

    insight_col2.warning(f"📉 Minimum {selected_column}: {min_value}")

    insight_col2.error(f"💰 Total {selected_column}: {total_value:.2f}")

    # ==================================================
    # ADVANCED INSIGHTS
    # ==================================================

    st.subheader("🧠 Advanced Insights")

    highest_value = filtered_df[selected_column].max()
    lowest_value = filtered_df[selected_column].min()

    st.success(f"🏆 Highest {selected_column}: {highest_value}")

    st.warning(f"📉 Lowest {selected_column}: {lowest_value}")

    missing_count = filtered_df.isnull().sum().sum()

    if missing_count > 0:
        st.error(f"⚠️ Dataset contains {missing_count} missing values")
    else:
        st.success("✅ No missing values detected")

    total_cells = filtered_df.shape[0] * filtered_df.shape[1]

    quality_score = (
        (total_cells - missing_count) / total_cells
    ) * 100

    st.info(f"📊 Data Quality Score: {quality_score:.2f}%")

    # ==================================================
    # TOP CATEGORY ANALYSIS
    # ==================================================

    st.subheader("🏆 Top Category Analysis")

    categorical_columns = []

    for col in filtered_df.select_dtypes(
        include=["object"]
    ).columns:

        if 2 <= filtered_df[col].nunique() <= 20:

            categorical_columns.append(col)

    if len(categorical_columns) > 0:

        selected_category_column = st.selectbox(
            "Select Category for Analysis",
            categorical_columns
        )

        top_category = (
            filtered_df[selected_category_column]
            .value_counts()
            .idxmax()
        )

        top_count = (
            filtered_df[selected_category_column]
            .value_counts()
            .max()
        )

        st.success(
            f"🏆 Most Frequent {selected_category_column}: "
            f"{top_category}"
        )

        st.info(
            f"📊 Occurrences: {top_count}"
        )

    else:

        st.warning(
            "No categorical columns available."
        )

    # ==================================================
    # OUTLIER DETECTION
    # ==================================================

    st.subheader("🚨 Outlier Detection")

    outliers = detect_outliers(
        filtered_df,
        selected_column
    )

    if len(outliers) > 0:

        st.warning(
            f"⚠️ {len(outliers)} Outlier(s) Detected"
        )

        st.dataframe(
            outliers[
                [selected_column]
            ]
        )

    else:

        st.success(
            "✅ No Outliers Detected"
        )

    # ==================================================
    # SALES PREDICTION
    # ==================================================

    st.subheader("🤖 Sales Prediction")

    if "Quantity" in filtered_df.columns and "Sales" in filtered_df.columns:

        prediction_df = filtered_df[
            ["Quantity", "Sales"]
        ].dropna()

        X = prediction_df[["Quantity"]]

        y = prediction_df["Sales"]

        model = LinearRegression()

        model.fit(X, y)

        future_quantity = st.number_input(
            "Enter Future Quantity",
            1,
            100,
            10
        )

        prediction = model.predict(
            [[future_quantity]]
        )

        st.success(
            f"📈 Predicted Sales: ₹{prediction[0]:,.2f}"
        )

    else:

        st.warning(
            "Dataset must contain Quantity and Sales columns."
        )

    # ==================================================
    # SALES FORECASTING
    # ==================================================

    st.subheader("🚀 Sales Forecasting")

    if "Sales" in filtered_df.columns:

        sales_series = (
            filtered_df["Sales"]
            .dropna()
            .reset_index(drop=True)
        )

        forecast_days = st.slider(
            "Forecast Future Days",
            min_value=1,
            max_value=30,
            value=7
        )

        forecast_df = generate_forecast(
            sales_series,
            forecast_days
        )

        st.dataframe(forecast_df)


        # ====================================
        # FORECAST GRAPH
        # ====================================

        forecast_fig, forecast_ax = plt.subplots()

        forecast_ax.plot(
            forecast_df["Future Day"],
            forecast_df["Predicted Sales"]
        )

        forecast_ax.set_title(
            "Sales Forecast"
        )

        forecast_ax.set_xlabel(
            "Future Day"
        )

        forecast_ax.set_ylabel(
            "Predicted Sales"
        )

        st.pyplot(forecast_fig)

        forecast_fig.savefig("forecast.png")

        plt.close(forecast_fig)

    else:

        st.warning(
            "Sales column not found."
        )

    # ==================================================
    # AI GENERATED INSIGHTS
    # ==================================================

    st.subheader("🧠 AI Generated Insights")

    insights = generate_insights(
        filtered_df,
        outliers,
        quality_score,
        selected_category_column,
        top_category
    )

    for insight in insights:
        st.info(insight)

    # ==================================================
    # PDF REPORT
    # ==================================================

    st.subheader("📄 Executive Report")

    if st.button(
        "Generate PDF Report"
    ):

        pdf_file = generate_pdf_report(
            total_rows,
            total_columns,
            missing_values,
            selected_column,
            average_value,
            max_value,
            min_value,
            total_value,
            quality_score,
            insights,
            len(outliers),
            forecast_days
        )
        with open(
            pdf_file,
            "rb"
        ) as file:

            st.download_button(
                "📥 Download PDF Report",
                file,
                file_name=pdf_file,
                mime="application/pdf"
            )
