
from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


# ==================================================
# DASHBOARD COLOR THEME
# ==================================================

BG = "#101827"
PANEL = "#1B293B"
TEAL = "#20C7B5"
BLUE = "#5599FF"
ORANGE = "#FFB45B"
WHITE = "#F2F5F9"
MUTED = "#AAB7C7"


# ==================================================
# PLOT STYLE CONFIGURATION
# ==================================================

def setup_plot_style():
    """Apply a consistent professional dashboard theme."""

    sns.set_theme(style="white", context="notebook")

    plt.rcParams.update({
        "figure.facecolor": BG,
        "axes.facecolor": PANEL,
        "axes.edgecolor": PANEL,
        "axes.labelcolor": WHITE,
        "text.color": WHITE,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "font.family": "DejaVu Sans",
        "axes.titlecolor": WHITE
    })


# ==================================================
# SAVE VISUALIZATIONS
# ==================================================

def save_chart(
    fig: plt.Figure,
    filename: str,
    output_dir: Path
):
    """Save visualizations as high-resolution PNG files."""

    output_dir.mkdir(parents=True, exist_ok=True)

    file_path = output_dir / filename

    fig.savefig(
        file_path,
        dpi=300,
        facecolor=fig.get_facecolor(),
        bbox_inches="tight"
    )

    print(f"Chart saved: {filename}")

    plt.close(fig)


# ==================================================
# MONTHLY CONVERSION TREND
# ==================================================

def plot_monthly_conversion(
    monthly_data: pd.DataFrame,
    output_dir: Path
):
    """Visualize monthly e-commerce conversion performance."""

    setup_plot_style()

    month_order = [
        "Feb", "Mar", "Apr", "May", "June",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ]

    data = monthly_data.copy()

    data["Month"] = pd.Categorical(
        data["Month"],
        categories=month_order,
        ordered=True
    )

    data = data.sort_values("Month")

    fig, ax = plt.subplots(figsize=(11, 6))

    sns.lineplot(
        data=data,
        x="Month",
        y="ConversionRate",
        marker="o",
        linewidth=3,
        markersize=9,
        color=TEAL,
        ax=ax
    )

    ax.set_title(
        "Monthly Conversion Performance",
        fontsize=18,
        fontweight="bold",
        pad=18
    )

    ax.set_xlabel("Month", fontsize=12)
    ax.set_ylabel("Conversion Rate (%)", fontsize=12)

    ax.tick_params(
        axis="x",
        labelrotation=35,
        labelsize=10
    )

    ax.tick_params(axis="y", labelsize=10)

    ax.grid(alpha=0.15)

    save_chart(
        fig,
        "monthly_conversion_trend.png",
        output_dir
    )


# ==================================================
# VISITOR TYPE CONVERSION COMPARISON
# ==================================================

def plot_visitor_conversion(
    visitor_data: pd.DataFrame,
    output_dir: Path
):
    """Compare conversion rates across visitor categories."""

    setup_plot_style()

    data = visitor_data.sort_values(
        "ConversionRate",
        ascending=True
    )

    fig, ax = plt.subplots(figsize=(10, 6))

    sns.barplot(
        data=data,
        x="ConversionRate",
        y="VisitorType",
        color=BLUE,
        ax=ax
    )

    ax.set_title(
        "Conversion Performance by Visitor Type",
        fontsize=17,
        fontweight="bold",
        pad=18
    )

    ax.set_xlabel("Conversion Rate (%)", fontsize=12)
    ax.set_ylabel("Visitor Type", fontsize=12)

    ax.tick_params(labelsize=11)

    ax.grid(axis="x", alpha=0.15)

    save_chart(
        fig,
        "visitor_conversion_comparison.png",
        output_dir
    )


# ==================================================
# PURCHASE OUTCOME BREAKDOWN
# ==================================================

def plot_conversion_funnel(
    summary: dict,
    output_dir: Path
):
    """
    Visualize session purchase outcomes.

    Note: This is a purchase outcome breakdown,
    not a sequential browsing funnel.
    """

    setup_plot_style()

    labels = [
        "Total Sessions",
        "Purchased",
        "Not Purchased"
    ]

    values = [
        summary["Total Sessions"],
        summary["Converted Sessions"],
        summary["Non-Converted Sessions"]
    ]

    colors = [
        BLUE,
        TEAL,
        ORANGE
    ]

    fig, ax = plt.subplots(figsize=(10, 6))

    bars = ax.barh(
        labels,
        values,
        color=colors,
        height=0.55
    )

    ax.invert_yaxis()

    ax.set_title(
        "Session Purchase Breakdown",
        fontsize=18,
        fontweight="bold",
        pad=18
    )

    ax.set_xlabel(
        "Number of Sessions",
        fontsize=12
    )

    ax.tick_params(labelsize=11)

    ax.grid(axis="x", alpha=0.15)

    for bar, value in zip(bars, values):

        ax.text(
            value,
            bar.get_y() + bar.get_height() / 2,
            f"  {value:,}",
            va="center",
            color=WHITE,
            fontsize=11,
            fontweight="bold"
        )

    save_chart(
        fig,
        "conversion_session_breakdown.png",
        output_dir
    )


# ==================================================
# ENGAGEMENT CORRELATION HEATMAP
# ==================================================

def plot_engagement_heatmap(
    df: pd.DataFrame,
    output_dir: Path
):
    """Visualize correlations between engagement metrics."""

    setup_plot_style()

    columns = [
        "Administrative",
        "Informational",
        "ProductRelated",
        "BounceRates",
        "ExitRates",
        "PageValues",
        "SpecialDay"
    ]

    correlation = df[columns].corr()

    fig, ax = plt.subplots(figsize=(11, 8))

    sns.heatmap(
        correlation,
        annot=True,
        fmt=".2f",
        cmap="crest",
        linewidths=0.5,
        ax=ax,
        annot_kws={"size": 9}
    )

    ax.set_title(
        "Website Engagement Correlation Heatmap",
        fontsize=17,
        fontweight="bold",
        pad=18
    )

    ax.tick_params(labelsize=10)

    save_chart(
        fig,
        "engagement_correlation_heatmap.png",
        output_dir
    )


# ==================================================
# COMBINED E-COMMERCE KPI DASHBOARD
# ==================================================

def plot_conversion_dashboard(
    summary: dict,
    monthly_data: pd.DataFrame,
    visitor_data: pd.DataFrame,
    output_dir: Path
):
    """Generate a professional e-commerce analytics dashboard."""

    setup_plot_style()

    # Chronological month ordering
    month_order = [
        "Feb", "Mar", "Apr", "May", "June",
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ]

    monthly_plot = monthly_data.copy()

    monthly_plot["Month"] = pd.Categorical(
        monthly_plot["Month"],
        categories=month_order,
        ordered=True
    )

    monthly_plot = monthly_plot.sort_values("Month")

    fig = plt.figure(figsize=(17, 12))

    fig.suptitle(
        "E-COMMERCE CONVERSION ANALYTICS",
        fontsize=25,
        fontweight="bold",
        color=WHITE,
        y=0.97
    )

    # ------------------------------------------
    # KPI CARDS
    # ------------------------------------------

    kpis = [
        (
            "TOTAL SESSIONS",
            f"{summary['Total Sessions']:,}",
            BLUE
        ),
        (
            "PURCHASES",
            f"{summary['Converted Sessions']:,}",
            TEAL
        ),
        (
            "CONVERSION RATE",
            f"{summary['Conversion Rate (%)']:.2f}%",
            ORANGE
        )
    ]

    for i, (label, value, color) in enumerate(kpis):

        ax = fig.add_axes([
            0.07 + i * 0.30,
            0.78,
            0.25,
            0.12
        ])

        ax.set_facecolor(PANEL)
        ax.set_xticks([])
        ax.set_yticks([])

        for spine in ax.spines.values():
            spine.set_visible(False)

        ax.text(
            0.5,
            0.68,
            label,
            ha="center",
            color=MUTED,
            fontsize=12,
            fontweight="bold"
        )

        ax.text(
            0.5,
            0.27,
            value,
            ha="center",
            color=color,
            fontsize=27,
            fontweight="bold"
        )

    # ------------------------------------------
    # MONTHLY CONVERSION TREND
    # ------------------------------------------

    ax1 = fig.add_axes([
        0.08,
        0.44,
        0.55,
        0.24
    ])

    ax1.set_facecolor(PANEL)

    sns.lineplot(
        data=monthly_plot,
        x="Month",
        y="ConversionRate",
        marker="o",
        color=TEAL,
        linewidth=3,
        markersize=8,
        ax=ax1
    )

    ax1.set_title(
        "Monthly Conversion Trend",
        fontsize=15,
        fontweight="bold",
        pad=12
    )

    ax1.set_ylabel(
        "Conversion Rate (%)",
        fontsize=11
    )

    ax1.set_xlabel(
        "Month",
        fontsize=11
    )

    ax1.tick_params(
        axis="x",
        labelrotation=35,
        labelsize=10
    )

    ax1.tick_params(
        axis="y",
        labelsize=10
    )

    ax1.grid(alpha=0.15)

    # ------------------------------------------
    # VISITOR CONVERSION
    # ------------------------------------------

    ax2 = fig.add_axes([
        0.70,
        0.44,
        0.23,
        0.24
    ])

    ax2.set_facecolor(PANEL)

    visitor_plot = visitor_data.sort_values(
        "ConversionRate",
        ascending=True
    )

    sns.barplot(
        data=visitor_plot,
        x="ConversionRate",
        y="VisitorType",
        color=BLUE,
        ax=ax2
    )

    ax2.set_title(
        "Visitor Conversion",
        fontsize=15,
        fontweight="bold",
        pad=12
    )

    ax2.set_xlabel(
        "Rate (%)",
        fontsize=11
    )

    ax2.set_ylabel(
        "Visitor Type",
        fontsize=11
    )

    ax2.tick_params(labelsize=10)

    # ------------------------------------------
    # PURCHASE OUTCOME BREAKDOWN
    # ------------------------------------------

    ax3 = fig.add_axes([
        0.08,
        0.12,
        0.85,
        0.22
    ])

    ax3.set_facecolor(PANEL)

    labels = [
        "Purchased",
        "Not Purchased"
    ]

    values = [
        summary["Converted Sessions"],
        summary["Non-Converted Sessions"]
    ]

    bars = ax3.barh(
        labels,
        values,
        color=[TEAL, ORANGE],
        height=0.55
    )

    ax3.set_title(
        "Purchase Outcome Breakdown",
        fontsize=15,
        fontweight="bold",
        pad=12
    )

    ax3.set_xlabel(
        "Number of Sessions",
        fontsize=11
    )

    ax3.tick_params(labelsize=11)

    for bar, value in zip(bars, values):

        ax3.text(
            value,
            bar.get_y() + bar.get_height() / 2,
            f"  {value:,}",
            va="center",
            color=WHITE,
            fontsize=11,
            fontweight="bold"
        )

    ax3.grid(axis="x", alpha=0.15)

    # ------------------------------------------
    # SAVE DASHBOARD
    # ------------------------------------------

    save_chart(
        fig,
        "ecommerce_analytics_dashboard.png",
        output_dir
    )
