import pandas as pd
import numpy as np

def generate_insights(parsed_result: dict) -> dict:

    df: pd.DataFrame = parsed_result["dataframe"]
    metadata = parsed_result["metadata"]

    insights = []
    chart_data = {}

    summary = {}

    for col in df.columns:
        series = df[col].dropna()

        if series.empty:
            continue

        mean_val = float(series.mean())
        std_val = float(series.std())
        min_val = float(series.min())
        max_val = float(series.max())

        trend = "stable"
        if len(series) >= 2:
            if series.iloc[-1] > series.iloc[0]:
                trend = "up"
            elif series.iloc[-1] < series.iloc[0]:
                trend = "down"

        risk = "low"
        if std_val > mean_val * 0.5:
            risk = "high"
        elif std_val > mean_val * 0.2:
            risk = "medium"

        summary[col] = {
            "mean": mean_val,
            "std": std_val,
            "min": min_val,
            "max": max_val,
            "trend": trend,
            "risk": risk,
        }

        insights.append({
            "title": f"{col} Analysis",
            "keyFinding": f"{col} is trending {trend}",
            "value": f"Avg: {mean_val:,.2f}",
            "details": (
                f"{col} has an average of {mean_val:,.2f} "
                f"with variability (std) of {std_val:,.2f}. "
                f"Overall risk is assessed as {risk}."
            ),
            "recommendations": [
                "Monitor recent changes closely",
                "Investigate large deviations",
                "Compare with previous periods"
            ]
        })

        chart_data[col] = series.tolist()

    return {
        "summary": summary,
        "insights": insights,
        "chart_data": chart_data,
        "metadata": metadata,
    }