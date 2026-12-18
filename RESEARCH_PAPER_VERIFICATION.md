\# Research Paper Verification



\## Purpose



This document verifies the numerical results, analytical findings, and reproducibility statements reported in the final research paper:



\*\*Factory-to-Customer Shipping Route Efficiency Analysis for Nassau Candy Distributor\*\*



The verification is based on the supplied Nassau Candy Distributor dataset, the documented data-processing workflow, the processed dataset, the route analysis results, and the reproducibility script:



`scripts/compute\_research\_metrics.py`



The purpose of this file is to provide a transparent record showing how the research-paper results can be checked against the project analysis.



\---



\## 1. Dataset Scope Verification



The final research paper reports the following dataset and analytical scope:



| Metric | Reported Value | Verification Status |

|---|---:|---|

| Shipment Records | 4,130 | Verified |

| Unique Orders | 3,462 | Verified |

| Factories | 5 | Verified |

| States/Provinces | 57 | Verified |

| Customer Regions | 4 | Verified |

| Shipping Modes | 4 | Verified |

| Factory-to-State Routes | 159 | Verified |

| Factory-to-Region Routes | 18 | Verified |



These values are reproduced from the processed Nassau Candy dataset by `scripts/compute\_research\_metrics.py`.



\---



\## 2. Shipping Lead Time Verification



Shipping Lead Time is calculated as:



\*\*Shipping Lead Time = Ship Date − Order Date\*\*



The final research paper reports the following recorded lead-time statistics:



| Metric | Reported Value | Verification Status |

|---|---:|---|

| Count | 4,130 | Verified |

| Mean | 1,366.01 days | Verified |

| Minimum | 613 days | Verified |

| Median | 1,361 days | Verified |

| 75th Percentile | 1,598 days | Verified |

| Maximum | 1,965 days | Verified |



The reproducibility script independently calculates these values from the processed dataset.



The 75th percentile of \*\*1,598 days\*\* is used as the project delay threshold.



\---



\## 3. Shipping Mode Verification



The research paper reports the following shipment-record results by shipping mode:



| Ship Mode | Shipment Records | Average Recorded Lead Time |

|---|---:|---:|

| Standard Class | 2,445 | 1,354.83 days |

| Second Class | 799 | 1,372.39 days |

| First Class | 639 | 1,385.60 days |

| Same Day | 247 | 1,405.35 days |



These values are reproduced by the research-metrics script using the processed dataset.



The results represent recorded intervals between the supplied Order Date and Ship Date values. They should not be interpreted as independently verified real-world delivery durations.



\---



\## 4. Regional Performance Verification



The regional analysis reported in the research paper is supported by the processed dataset.



| Region | Shipment Records | Average Recorded Lead Time |

|---|---:|---:|

| Gulf | 644 | 1,344.42 days |

| Interior | 978 | 1,349.29 days |

| Atlantic | 1,213 | 1,373.10 days |

| Pacific | 1,295 | 1,382.74 days |



The Pacific region has the highest shipment-record volume and the highest average recorded lead time among the four regions.



\---



\## 5. Route Analysis Verification



The final route analysis contains \*\*159 factory-to-state routes\*\*.



The Route Efficiency Score is normalized to a scale from \*\*0 to 100\*\*.



| Route Metric | Result | Verification Status |

|---|---:|---|

| Route Records | 159 | Verified |

| Minimum Efficiency Score | 0.00 | Verified |

| Maximum Efficiency Score | 100.00 | Verified |



\### Fastest Recorded Route



\*\*Wicked Choccy's → Montana\*\*



\- Average Recorded Lead Time: \*\*704 days\*\*

\- Route Efficiency Score: \*\*100\*\*



\### Slowest Recorded Route



\*\*Secret Factory → Kentucky\*\*



\- Average Recorded Lead Time: \*\*1,888 days\*\*

\- Route Efficiency Score: \*\*0\*\*



These values are consistent with the finalized `route\_analysis.csv`.



\---



\## 6. Geographic Findings



The research paper identifies geographic areas that may require additional investigation based on combinations of recorded lead time and shipment volume.



Examples include:



\- Tennessee

\- Connecticut

\- Indiana

\- Colorado

\- Minnesota

\- Maryland

\- North Carolina

\- Washington

\- Pennsylvania

\- California



These locations are interpreted using both shipment volume and recorded lead-time performance rather than relying only on the single highest lead-time value.



The analysis therefore distinguishes between:



1\. High recorded lead time with low shipment volume.

2\. High shipment volume with moderate or poor recorded performance.

3\. Locations showing both meaningful shipment volume and elevated recorded lead time.



\---



\## 7. Key Performance Indicators



The research paper defines the following logistics-performance KPIs:



\- \*\*Shipping Lead Time\*\* — difference between recorded Ship Date and Order Date.

\- \*\*Average Lead Time\*\* — average recorded lead time for a selected group or route.

\- \*\*Route Volume\*\* — shipment volume associated with a route.

\- \*\*Delay Frequency\*\* — proportion of shipments exceeding the selected delay threshold.

\- \*\*Route Efficiency Score\*\* — normalized route-performance measure ranging from 0 to 100.



The default project delay threshold is the 75th percentile:



\*\*1,598 days\*\*



\---



\## 8. Research Paper Figures



The final research paper contains 16 analytical and dashboard figures.



| Figure | Description | Verification Basis |

|---|---|---|

| Figure 1 | Distribution of Recorded Shipping Lead Time | Processed dataset |

| Figure 2 | Shipping Lead Time Box Plot | Processed dataset |

| Figure 3 | Shipment Volume by Shipping Mode | Processed dataset |

| Figure 4 | Shipment Volume by Customer Region | Processed dataset |

| Figure 5 | Top 10 Customer States by Shipment Volume | Processed dataset |

| Figure 6 | Average Recorded Shipping Lead Time by Region | Processed dataset |

| Figure 7 | Shipment Volume by Factory | Processed dataset |

| Figure 8 | Top 10 Factory-to-State Routes by Recorded Average Lead Time | Route analysis |

| Figure 9 | Bottom 10 Factory-to-State Routes by Recorded Average Lead Time | Route analysis |

| Figure 10 | Shipment Volume vs. Average Recorded Lead Time by State | Processed dataset |

| Figure 11 | Average Recorded Shipping Lead Time by Ship Mode | Processed dataset |

| Figure 12 | Distribution of Route Efficiency Scores | Route analysis |

| Figure 13 | Route Efficiency Overview | Streamlit dashboard |

| Figure 14 | Geographic Shipping Map | Streamlit dashboard |

| Figure 15 | Ship Mode Performance Comparison | Streamlit dashboard |

| Figure 16 | Route Drill-Down and Shipment Timeline | Streamlit dashboard |



The figures are intended to visualize results generated through the documented analytical workflow.



\---



\## 9. Data Integrity and Date Interpretation



The analysis retains the recorded \*\*Order Date\*\* and \*\*Ship Date\*\* values supplied in the original dataset.



The project does not artificially modify, cap, shorten, or replace these dates to make the lead-time results appear more realistic.



The resulting lead times are therefore treated as:



\*\*Recorded dataset lead times\*\*



rather than independently verified real-world delivery durations.



The supplied data contains Order Dates from 2024–2025 and Ship Dates extending from 2026–2030. This produces unusually large recorded lead-time intervals.



This limitation is explicitly documented in the research paper and should be considered when interpreting operational implications.



\---



\## 10. Reproducibility



The principal numerical research metrics can be reproduced using:



```text

scripts/compute\_research\_metrics.py

```



Run from the project root with:



```text

python scripts/compute\_research\_metrics.py

```



The script reads:



```text

data/processed\_nassau\_candy.csv

data/route\_analysis.csv

```



and calculates the principal dataset-scope, lead-time, shipping-mode, regional, and route-level metrics.



The script was executed successfully during final project verification.



\---



\## 11. Consistency Statement



The research paper, processed dataset, route analysis results, dashboard analysis, and reproducibility script are intended to use the same documented analytical workflow.



The numerical results reported in the research paper are derived from the supplied Nassau Candy Distributor dataset and the documented project workflow.



No numerical result has been manually altered to improve the apparent performance of a route, region, factory, or shipping mode.



\---



\## 12. Verification Result



\*\*Research Paper Verification Status: PASSED\*\*



The major numerical results reported in the final research paper are consistent with the finalized project analysis and reproducibility workflow.



The verification confirms:



\- Dataset scope is consistent.

\- Shipping Lead Time statistics are consistent.

\- Delay threshold is consistent.

\- Shipping-mode results are consistent.

\- Regional results are consistent.

\- Route count is consistent.

\- Route Efficiency Score range is consistent.

\- Fastest and slowest recorded routes are consistent.

\- The recorded-date limitation is explicitly documented.

\- The reproducibility script executes successfully.



\---



\## 13. Related Verification Files



This project also includes:



\- `scripts/compute\_research\_metrics.py`

\- `reports/executive\_summary/EXECUTIVE\_SUMMARY\_DATA\_VERIFICATION.md`

\- `FINAL\_QA\_REPORT.md`



Together, these files provide reproducibility, research-paper verification, executive-summary verification, and final project-quality documentation.

