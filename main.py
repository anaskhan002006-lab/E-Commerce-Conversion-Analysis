
from pathlib import Path

import pandas as pd

# ==========================================
# MODULE IMPORTS
# ==========================================

from src.data_loader import (
    load_dataset,
    display_dataset_overview
)

from src.data_cleaning import clean_dataset

from src.conversion_analysis import (
    calculate_conversion_summary,
    generate_conversion_reports
)

from src.visualization import (
    plot_monthly_conversion,
    plot_visitor_conversion,
    plot_conversion_funnel,
    plot_engagement_heatmap,
    plot_conversion_dashboard
)

from src.business_insights import (
    generate_business_insights,
    display_business_insights
)


# ==========================================
# PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = (
    BASE_DIR
    / "data"
    / "online_shoppers_intention.csv"
)

OUTPUT_DIR = BASE_DIR / "outputs"

CHARTS_DIR = OUTPUT_DIR / "charts"

REPORTS_DIR = OUTPUT_DIR / "reports"


# ==========================================
# OUTPUT DIRECTORY SETUP
# ==========================================

def create_output_directories():
    """Create project output directories."""

    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# SAVE ANALYSIS REPORTS
# ==========================================

def save_conversion_reports(reports: dict):
    """Save segment analysis reports as CSV files."""

    for report_name, report_data in reports.items():

        file_path = (
            REPORTS_DIR
            / f"{report_name}_analysis.csv"
        )

        report_data.to_csv(
            file_path,
            index=False
        )

        print(f"Saved: {file_path.name}")


def save_conversion_summary(summary: dict):
    """Save overall conversion summary."""

    summary_path = (
        REPORTS_DIR
        / "conversion_summary.csv"
    )

    pd.DataFrame([summary]).to_csv(
        summary_path,
        index=False
    )

    print(f"Saved: {summary_path.name}")


def save_business_insights(insights: list):
    """Save business insights in a text file."""

    insights_path = (
        REPORTS_DIR
        / "business_insights.txt"
    )

    with open(
        insights_path,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            "E-COMMERCE CONVERSION RATE ANALYSIS\n"
        )

        file.write("=" * 45 + "\n\n")

        for number, insight in enumerate(
            insights,
            start=1
        ):

            file.write(
                f"{number}. {insight}\n\n"
            )

    print(f"Saved: {insights_path.name}")


# ==========================================
# MAIN EXECUTION
# ==========================================

def main():

    print("\n" + "=" * 60)

    print(
        "          E-COMMERCE CONVERSION ANALYSIS"
    )

    print("=" * 60)

    try:

        # Step 1: Prepare output folders
        print("\n[1/7] PREPARING PROJECT DIRECTORIES")

        create_output_directories()

        # Step 2: Load dataset
        print("\n[2/7] LOADING DATASET")

        df = load_dataset(DATA_PATH)

        # Step 3: Display dataset overview
        print("\n[3/7] DATASET OVERVIEW")

        display_dataset_overview(df)

        # Step 4: Clean dataset
        print("\n[4/7] DATA CLEANING")

        cleaned_df = clean_dataset(df)

        # Step 5: Perform conversion analysis
        print("\n[5/7] CONVERSION ANALYSIS")

        summary = calculate_conversion_summary(
            cleaned_df
        )

        print("\nOVERALL CONVERSION SUMMARY")

        for metric, value in summary.items():

            print(f"{metric}: {value}")

        # Generate segment reports
        reports = generate_conversion_reports(
            cleaned_df
        )

        print("\nSEGMENT ANALYSIS")

        for report_name, report_data in reports.items():

            print(
                f"\n--- {report_name.upper()} ---"
            )

            print(
                report_data.to_string(index=False)
            )

        # Save CSV reports
        save_conversion_reports(reports)

        save_conversion_summary(summary)

        # Step 6: Generate visualizations
        print("\n[6/7] GENERATING VISUALIZATIONS")

        plot_monthly_conversion(
            reports["monthly"],
            CHARTS_DIR
        )

        plot_visitor_conversion(
            reports["visitor_type"],
            CHARTS_DIR
        )

        plot_conversion_funnel(
            summary,
            CHARTS_DIR
        )

        plot_engagement_heatmap(
            cleaned_df,
            CHARTS_DIR
        )

        plot_conversion_dashboard(
            summary,
            reports["monthly"],
            reports["visitor_type"],
            CHARTS_DIR
        )

        # Step 7: Generate business insights
        print("\n[7/7] GENERATING BUSINESS INSIGHTS")

        insights = generate_business_insights(
            cleaned_df,
            summary,
            reports
        )

        display_business_insights(insights)

        save_business_insights(insights)

        # Final status
        print("\n" + "=" * 60)

        print(
            "       PROJECT EXECUTED SUCCESSFULLY!"
        )

        print("=" * 60)

        print(
            f"\nCharts directory: {CHARTS_DIR}"
        )

        print(
            f"Reports directory: {REPORTS_DIR}"
        )

    except FileNotFoundError as error:

        print(f"\nFILE ERROR: {error}")

    except (ValueError, KeyError) as error:

        print(f"\nDATA ERROR: {error}")

    except Exception as error:

        print(
            f"\nUNEXPECTED ERROR: "
            f"{type(error).__name__}: {error}"
        )


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()
