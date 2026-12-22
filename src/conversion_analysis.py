
import pandas as pd


def calculate_conversion_summary(df: pd.DataFrame) -> dict:
    """Calculate overall e-commerce conversion metrics."""

    total_sessions = len(df)
    converted_sessions = int(df["Revenue"].sum())
    non_converted_sessions = total_sessions - converted_sessions

    conversion_rate = (
        converted_sessions / total_sessions * 100
        if total_sessions else 0
    )

    return {
        "Total Sessions": total_sessions,
        "Converted Sessions": converted_sessions,
        "Non-Converted Sessions": non_converted_sessions,
        "Conversion Rate (%)": round(conversion_rate, 2),
    }


def analyze_conversion_by_segment(
    df: pd.DataFrame,
    segment_column: str
) -> pd.DataFrame:
    """Calculate conversion metrics for a selected segment."""

    result = (
        df.groupby(segment_column, dropna=False)["Revenue"]
        .agg(
            TotalSessions="count",
            ConvertedSessions="sum",
            ConversionRate="mean"
        )
        .reset_index()
    )

    result["ConversionRate"] = (
        result["ConversionRate"] * 100
    ).round(2)

    return result.sort_values(
        "ConversionRate",
        ascending=False
    )


def generate_conversion_reports(
    df: pd.DataFrame
) -> dict:
    """Generate conversion reports for key business segments."""

    reports = {
        "monthly": analyze_conversion_by_segment(df, "Month"),
        "visitor_type": analyze_conversion_by_segment(
            df, "VisitorType"
        ),
        "weekend": analyze_conversion_by_segment(df, "Weekend"),
        "operating_system": analyze_conversion_by_segment(
            df, "OperatingSystems"
        ),
        "browser": analyze_conversion_by_segment(df, "Browser"),
        "traffic": analyze_conversion_by_segment(df, "TrafficType"),
    }

    return reports
