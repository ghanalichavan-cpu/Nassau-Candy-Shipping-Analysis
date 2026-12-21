# Factory-to-Customer Shipping Route Efficiency Analysis

## Project Overview

This project analyzes factory-to-customer shipping routes for Nassau Candy Distributor to identify route efficiency, shipping delays, regional bottlenecks, and differences across shipping modes.

The analysis uses the supplied Nassau Candy Distributor dataset and a documented data-processing workflow to calculate shipping lead time, route-level performance, delay frequency, and regional insights.

## Objectives

- Analyze factory-to-customer shipping efficiency
- Calculate Shipping Lead Time
- Identify efficient and delayed routes
- Compare shipping performance across regions and ship modes
- Identify geographic bottlenecks
- Provide interactive route-level analysis through a Streamlit dashboard
- Support operational decision-making through research findings and recommendations

## Dataset

The project uses the supplied Nassau Candy Distributor dataset.

Key fields include:

- Row ID
- Order ID
- Order Date
- Ship Date
- Ship Mode
- Country/Region
- City
- State/Province
- Postal Code
- Region
- Product ID
- Product Name
- Sales
- Units
- Gross Profit
- Cost

The processed dataset contains **4,130 records**.

## Methodology

The workflow includes:

1. Data validation and cleaning
2. Shipping Lead Time calculation
3. Factory-to-customer route mapping
4. Route-level aggregation
5. Regional analysis
6. Ship Mode comparison
7. Delay threshold analysis
8. Bottleneck identification
9. Interactive dashboard development
10. Research paper and executive summary preparation

## Key Analysis

The project evaluates:

- Average Shipping Lead Time
- Route Volume
- Delay Frequency
- Route-level performance
- Regional shipping performance
- Ship Mode performance
- Top and bottom performing routes
- Geographic bottlenecks

The delay threshold used in the analysis is the **75th percentile of Shipping Lead Time (1,598 days)**.

The reported numerical results are derived from the supplied Nassau Candy Distributor dataset and the documented analysis workflow. The original Order Date and Ship Date values are retained without artificial modification or capping.

## Streamlit Dashboard

The interactive dashboard provides:

- Route Efficiency Overview
- Regional and geographic analysis
- Ship Mode Comparison
- Route Drill-Down
- Date range filtering
- Region and State filtering
- Ship Mode filtering
- Lead-time threshold filtering

## Project Structure

```text
Nassau-Candy-Shipping-Analysis/
│
├── app/
│   ├── app.py
│   └── requirements.txt
│
├── data/
│   ├── original_dataset.csv
│   ├── processed_nassau_candy.csv
│   └── route_analysis.csv
│
├── images/
│   ├── 01_Title_Page.png
│   └── Project figures and dashboard screenshots
│
├── notebooks/
│   └── Nassau_Candy_EDA.ipynb
│
├── reports/
│   ├── Nassau_Candy_Shipping_Route_Efficiency_Research_Paper.pdf
│   └── executive_summary/
│       ├── Nassau_Candy_Executive_Summary.pdf
│       └── EXECUTIVE_SUMMARY_DATA_VERIFICATION.md
│
├── scripts/
│   └── compute_research_metrics.py
│
├── videos/
│   └── Nassau Candy Shipping Route Efficiency Analysis.mp4
│
├── FINAL_QA_REPORT.md
├── RESEARCH_PAPER_VERIFICATION.md
└── README.md
```

## Verification and Reproducibility

The project includes verification and quality-assurance documentation to support reproducibility and consistency between the research paper, processed dataset, and analysis workflow.

Key verification files include:

- `scripts/compute_research_metrics.py`
- `RESEARCH_PAPER_VERIFICATION.md`
- `FINAL_QA_REPORT.md`

## Deliverables

- Research Paper
- Executive Summary
- Interactive Streamlit Dashboard
- Exploratory Data Analysis Notebook
- Project Explanation Video
- Reproducibility and Quality-Assurance Documentation

## Dashboard

The project is deployed as an interactive Streamlit application for exploring route efficiency, geographic bottlenecks, shipping modes, and route-level performance.

## Author

**Ghanali Chavan**

Factory-to-Customer Shipping Route Efficiency Analysis  
Nassau Candy Distributor


