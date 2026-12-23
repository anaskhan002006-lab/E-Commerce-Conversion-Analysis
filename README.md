
# E-Commerce Conversion Rate Analysis

An end-to-end Python data analytics project that explores e-commerce visitor behaviour, identifies conversion patterns, and generates actionable business insights using the Online Shoppers Purchasing Intention Dataset.

## Project Overview

The objective of this project is to understand customer browsing behaviour and analyse which factors are associated with successful purchases.

The project examines website sessions, visitor categories, monthly conversion performance, and website engagement metrics.

It also generates automated reports and visualizations to support data-driven business decisions.

## Project Objectives

- Calculate the overall e-commerce conversion rate.
- Analyse conversion performance across different visitor types.
- Compare monthly conversion trends.
- Examine weekday and weekend conversion behaviour.
- Analyse conversion patterns across browsers, operating systems, and traffic sources.
- Explore relationships between website engagement metrics.
- Generate business insights from the analysis.

## Dataset

**Dataset:** Online Shoppers Purchasing Intention Dataset

**Source:** UCI Machine Learning Repository

**Dataset link:** https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset

The dataset contains website session information, including:

- Administrative and informational page visits
- Product-related page visits
- Page visit durations
- Bounce rates and exit rates
- Page values
- Visitor type
- Browser and operating system
- Traffic type
- Revenue (purchase outcome)

The original dataset contains 12,330 sessions and 18 features.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Project Structure

```text
E-Commerce-Conversion-Analysis/
│
├── data/
│   └── online_shoppers_intention.csv
│
├── outputs/
│   ├── charts/
│   │   ├── conversion_session_breakdown.png
│   │   ├── engagement_correlation_heatmap.png
│   │   ├── ecommerce_analytics_dashboard.png
│   │   ├── monthly_conversion_trend.png
│   │   └── visitor_conversion_comparison.png
│   │
│   └── reports/
│
├── screenshots/
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── conversion_analysis.py
│   ├── visualization.py
│   └── business_insights.py
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── LICENSE
```

## Analysis Performed

### 1. Data Loading and Cleaning

- Loaded the dataset using Pandas.
- Validated the required columns.
- Checked missing values and duplicate records.
- Removed duplicate records.
- Validated numeric fields and purchase outcomes.

### 2. Conversion Rate Analysis

Calculated:

- Total sessions
- Converted sessions
- Non-converted sessions
- Overall conversion rate

Conversion rate formula:

```text
Conversion Rate =
(Purchased Sessions / Total Sessions) * 100
```

### 3. Customer Segment Analysis

Examined conversion performance by:

- Visitor type
- Month
- Weekend status
- Operating system
- Browser
- Traffic type

### 4. Data Visualization

Generated five visualizations:

- Monthly conversion trend
- Visitor conversion comparison
- Session purchase outcome breakdown
- Website engagement correlation heatmap
- Combined e-commerce analytics dashboard

### 5. Business Insights

Generated descriptive findings related to:

- Overall conversion performance
- Visitor-type conversion differences
- Highest-performing month
- Weekday and weekend conversion
- Page values and bounce rates across purchase outcomes

## Key Project Metrics

The current analysis run produced:

| Metric | Result |
|---|---:|
| Total Sessions | 12,205 |
| Converted Sessions | 1,908 |
| Non-Converted Sessions | 10,297 |
| Conversion Rate | 15.63% |

Note: These are results after the project's duplicate-removal cleaning step. The original dataset contains 12,330 sessions.

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/anaskhan002006-lab/E-Commerce-Conversion-Analysis.git
```

### 2. Navigate to the project directory

```bash
cd E-Commerce-Conversion-Analysis
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```bash
venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the project

```bash
python main.py
```

The generated charts and reports will be saved automatically inside the `outputs/` directory.

## Project Outcome

This project demonstrates practical data analytics skills, including data cleaning, exploratory analysis, conversion metrics, data visualization, modular Python development, and business insight generation.

## Author

** Anas Khan **

GitHub: https://github.com/anaskhan002006-lab


---

**Project 2 of 4 — CODTECH Data Analytics Internship**


## Internship Details

- **Organization:** CODTECH IT Solutions Pvt. Ltd.
- **Internship Role:** Data Analytics Intern
- **Intern ID:** CIS1288
- **Project:** Project 2 of 4