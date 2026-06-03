def generate_insights(
    filtered_df,
    outliers,
    quality_score,
    selected_category_column,
    top_category
):

    insights = []

    # Sales Trend
    if "Sales" in filtered_df.columns:

        avg_sales = filtered_df["Sales"].mean()

        if filtered_df["Sales"].iloc[-1] > avg_sales:

            insights.append(
                "📈 Sales show an upward trend."
            )

        else:

            insights.append(
                "📉 Sales are below the average trend."
            )

    # Outliers

    if len(outliers) > 0:

        insights.append(
            f"🚨 {len(outliers)} significant outlier(s) detected."
        )

    else:

        insights.append(
            "✅ No major outliers detected."
        )

    # Data Quality

    if quality_score >= 95:

        insights.append(
            "✅ Dataset quality is excellent."
        )

    elif quality_score >= 80:

        insights.append(
            "⚠️ Dataset quality is acceptable."
        )

    else:

        insights.append(
            "❌ Dataset quality requires improvement."
        )

    # Category

    insights.append(
        f"🏆 Most frequent {selected_category_column}: {top_category}"
    )

    # Correlation

    if (
        "Sales" in filtered_df.columns
        and
        "Profit" in filtered_df.columns
    ):

        corr = filtered_df[
            ["Sales", "Profit"]
        ].corr().iloc[0, 1]

        if corr > 0.7:

            insights.append(
                "📊 Sales and Profit show strong positive correlation."
            )

    return insights