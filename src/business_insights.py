
import pandas as pd


def generate_business_insights(
    df: pd.DataFrame,
    conversion_summary: dict,
    conversion_reports: dict
) -> list[str]:
    """Generate business insights from e-commerce conversion data."""

    insights = []

    # Overall conversion performance
    conversion_rate = conversion_summary["Conversion Rate (%)"]

    insights.append(
        f"Overall, {conversion_rate:.2f}% of website sessions "
        "resulted in a purchase."
    )

    # Visitor type analysis
    visitor_data = conversion_reports["visitor_type"]

    if not visitor_data.empty:
        best_visitor = visitor_data.iloc[0]

        insights.append(
            f"The highest conversion rate was recorded for "
            f"{best_visitor['VisitorType']} visitors "
            f"at {best_visitor['ConversionRate']:.2f}%."
        )

    # Monthly performance
    monthly_data = conversion_reports["monthly"]

    if not monthly_data.empty:
        best_month = monthly_data.loc[
            monthly_data["ConversionRate"].idxmax()
        ]

        insights.append(
            f"{best_month['Month']} had the highest monthly "
            f"conversion rate at "
            f"{best_month['ConversionRate']:.2f}%."
        )

    # Weekday vs weekend analysis
    weekend_data = conversion_reports["weekend"]

    if not weekend_data.empty:
        best_day_type = weekend_data.iloc[0]

        day_type = (
            "Weekend" if best_day_type["Weekend"] is True
            else "Weekday"
        )

        insights.append(
            f"{day_type} sessions achieved a conversion rate "
            f"of {best_day_type['ConversionRate']:.2f}%."
        )

    # Engagement comparison
    engagement = (
        df.groupby("Revenue")[
            ["PageValues", "BounceRates", "ExitRates"]
        ]
        .mean()
    )

    if True in engagement.index and False in engagement.index:
        purchase_page_value = engagement.loc[True, "PageValues"]
        nonpurchase_page_value = engagement.loc[False, "PageValues"]

        insights.append(
            f"Sessions resulting in purchases had an average "
            f"page value of {purchase_page_value:.2f}, compared "
            f"with {nonpurchase_page_value:.2f} for sessions "
            "without purchases."
        )

        purchase_bounce = engagement.loc[True, "BounceRates"]
        nonpurchase_bounce = engagement.loc[False, "BounceRates"]

        insights.append(
            f"The average bounce rate was {purchase_bounce:.4f} "
            f"for purchasing sessions and "
            f"{nonpurchase_bounce:.4f} for non-purchasing sessions."
        )

    return insights


def display_business_insights(insights: list[str]) -> None:
    """Print business insights in a readable format."""

    print("\n========== BUSINESS INSIGHTS ==========")

    for number, insight in enumerate(insights, start=1):
        print(f"{number}. {insight}")
