\# Factory-to-Customer Shipping Route Efficiency Analysis



\## Project Overview



This project analyzes factory-to-customer shipping routes for Nassau Candy Distributor to identify route efficiency, shipping delays, regional bottlenecks, and differences across shipping modes.



The analysis uses the supplied Nassau Candy Distributor dataset and a documented data-processing workflow to calculate shipping lead time, route-level performance, delay frequency, and regional insights.



\## Objectives



\- Analyze factory-to-customer shipping efficiency

\- Calculate Shipping Lead Time

\- Identify efficient and delayed routes

\- Compare shipping performance across regions and ship modes

\- Identify geographic bottlenecks

\- Provide interactive route-level analysis through a Streamlit dashboard

\- Support operational decision-making through research findings and recommendations



\## Dataset



The project uses the supplied Nassau Candy Distributor dataset.



Key fields include:



\- Order ID

\- Order Date

\- Ship Date

\- Ship Mode

\- Customer Location

\- Region

\- State/Province

\- Product Information

\- Sales

\- Units

\- Gross Profit

\- Cost



The processed dataset contains \*\*4,130 records\*\*.



\## Methodology



The workflow includes:



1\. Data validation and cleaning

2\. Shipping Lead Time calculation

3\. Factory-to-customer route mapping

4\. Route-level aggregation

5\. Regional analysis

6\. Ship Mode comparison

7\. Delay threshold analysis

8\. Bottleneck identification

9\. Interactive dashboard development

10\. Research paper and executive summary preparation



\## Key Analysis



The project evaluates:



\- Average Shipping Lead Time

\- Route Volume

\- Delay Frequency

\- Route-level performance

\- Regional shipping performance

\- Ship Mode performance

\- Top and bottom performing routes

\- Geographic bottlenecks



The delay threshold used in the analysis is the \*\*75th percentile of Shipping Lead Time (1,598 days)\*\*.



\## Streamlit Dashboard



The interactive dashboard provides:



\- Route Efficiency Overview

\- Regional and geographic analysis

\- Ship Mode Comparison

\- Route Drill-Down

\- Date range filtering

\- Region and State filtering

\- Ship Mode filtering

\- Lead-time threshold filtering



\## Project Structure



```text

Nassau-Candy-Shipping-Analysis/

│

├── app/

│   ├── app.py

│   └── requirements.txt

│

├── data/

│   ├── original\_dataset.csv

│   ├── processed\_nassau\_candy.csv

│   └── route\_analysis.csv

│

├── images/

│   └── Project figures and dashboard screenshots

│

├── notebooks/

│   └── Nassau\_Candy\_EDA.ipynb

│

├── reports/

│   ├── Research Paper

│   └── executive\_summary/

│

├── scripts/

│   └── compute\_research\_metrics.py

│

├── videos/

│   └── Project Explanation Video

│

├── FINAL\_QA\_REPORT.md

├── RESEARCH\_PAPER\_VERIFICATION.md

└── README.md

