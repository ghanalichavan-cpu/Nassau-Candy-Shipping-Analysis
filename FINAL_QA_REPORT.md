\# Final QA Report



\## Nassau Candy Shipping Analysis



\### Factory-to-Customer Shipping Route Efficiency Analysis for Nassau Candy Distributor



\---



\## 1. Purpose



This document records the final quality-assurance checks performed for the Nassau Candy Shipping Analysis project.



The objective is to confirm that the finalized dataset, analytical workflow, research paper, executive summary, Streamlit dashboard, reproducibility files, and project repository are internally consistent and ready for final submission.



\---



\## 2. Project Scope Verification



| Component | Status |

|---|---|

| Project problem definition | PASS |

| Dataset preparation | PASS |

| Data cleaning | PASS |

| Feature engineering | PASS |

| Exploratory Data Analysis | PASS |

| Route efficiency analysis | PASS |

| Delay and bottleneck analysis | PASS |

| Geographic analysis | PASS |

| Shipping-mode analysis | PASS |

| KPI development | PASS |

| Streamlit dashboard | PASS |

| Research paper | PASS |

| Executive summary | PASS |

| Reproducibility documentation | PASS |



\---



\## 3. Dataset Verification



The finalized processed dataset was checked for the principal project scope metrics.



| Metric | Verified Result | Status |

|---|---:|---|

| Shipment Records | 4,130 | PASS |

| Unique Orders | 3,462 | PASS |

| Factories | 5 | PASS |

| States/Provinces | 57 | PASS |

| Customer Regions | 4 | PASS |

| Shipping Modes | 4 | PASS |

| Factory-to-State Routes | 159 | PASS |

| Factory-to-Region Routes | 18 | PASS |



\---



\## 4. Shipping Lead Time Verification



The project calculates Shipping Lead Time using the recorded Order Date and Ship Date values.



| Metric | Verified Result | Status |

|---|---:|---|

| Mean | 1,366.01 days | PASS |

| Minimum | 613 days | PASS |

| Median | 1,361 days | PASS |

| 75th Percentile | 1,598 days | PASS |

| Maximum | 1,965 days | PASS |

| Delay Threshold | 1,598 days | PASS |



The lead-time values were reproduced successfully using:



`scripts/compute\_research\_metrics.py`



\---



\## 5. Shipping Mode Verification



| Ship Mode | Shipment Records | Average Recorded Lead Time | Status |

|---|---:|---:|---|

| Standard Class | 2,445 | 1,354.83 days | PASS |

| Second Class | 799 | 1,372.39 days | PASS |

| First Class | 639 | 1,385.60 days | PASS |

| Same Day | 247 | 1,405.35 days | PASS |



\---



\## 6. Regional Verification



| Region | Shipment Records | Average Recorded Lead Time | Status |

|---|---:|---:|---|

| Gulf | 644 | 1,344.42 days | PASS |

| Interior | 978 | 1,349.29 days | PASS |

| Atlantic | 1,213 | 1,373.10 days | PASS |

| Pacific | 1,295 | 1,382.74 days | PASS |



\---



\## 7. Route Analysis Verification



The finalized route-analysis dataset contains \*\*159 factory-to-state routes\*\*.



The Route Efficiency Score ranges from \*\*0 to 100\*\*.



| Check | Result | Status |

|---|---:|---|

| Route records | 159 | PASS |

| Minimum efficiency score | 0.00 | PASS |

| Maximum efficiency score | 100.00 | PASS |

| Fastest recorded route | Wicked Choccy's → Montana | PASS |

| Fastest average recorded lead time | 704 days | PASS |

| Slowest recorded route | Secret Factory → Kentucky | PASS |

| Slowest average recorded lead time | 1,888 days | PASS |



\---



\## 8. Research Paper Verification



The final research paper was reviewed for:



\- Dataset description

\- Methodology

\- Data-cleaning explanation

\- Feature engineering

\- Route aggregation

\- Efficiency benchmarking

\- Geographic bottleneck analysis

\- Shipping-mode analysis

\- KPI definitions

\- Dashboard documentation

\- Results and discussion

\- Recommendations

\- Limitations

\- Conclusion

\- References

\- Numerical consistency

\- Figure numbering and captions



\*\*Research Paper Status: PASS\*\*



The final research paper contains \*\*21 sections and 16 figures\*\*.



\---



\## 9. Executive Summary Verification



The Executive Summary was checked against the finalized project analysis.



Verified components include:



\- Dataset scope

\- Shipping performance findings

\- Route efficiency findings

\- Geographic observations

\- Shipping-mode observations

\- Key recommendations

\- Data interpretation limitations



Supporting verification file:



`reports/executive\_summary/EXECUTIVE\_SUMMARY\_DATA\_VERIFICATION.md`



\*\*Executive Summary Status: PASS\*\*



\---



\## 10. Streamlit Dashboard Verification



The Streamlit dashboard was tested locally using:



```text

streamlit run app\\app.py

```



The dashboard was checked for:



\- Route Efficiency Overview

\- Geographic Shipping Map

\- Ship Mode Performance Comparison

\- Route Drill-Down

\- Shipment timeline

\- Region filter

\- State filter

\- Ship Mode filter

\- Order Date range filter

\- Lead-time threshold filter

\- Route-level results

\- KPI values



The dashboard was successfully opened and tested locally.



The deployed Streamlit application is also available through the project's Streamlit deployment.



\*\*Dashboard Status: PASS\*\*



\---



\## 11. Reproducibility Verification



The project contains the following reproducibility and verification files:



\### Reproducibility Script



`scripts/compute\_research\_metrics.py`



The script was executed successfully and reproduced the principal project metrics.



\### Research Paper Verification



`RESEARCH\_PAPER\_VERIFICATION.md`



This file documents the consistency between the research paper and the finalized analytical results.



\### Executive Summary Verification



`reports/executive\_summary/EXECUTIVE\_SUMMARY\_DATA\_VERIFICATION.md`



This file verifies the key numerical results reported in the Executive Summary.



\### Final QA Report



`FINAL\_QA\_REPORT.md`



This document records the final project quality checks.



\*\*Reproducibility Status: PASS\*\*



\---



\## 12. Date and Lead-Time Integrity



The project retains the recorded Order Date and Ship Date values supplied in the dataset.



No artificial date modification, lead-time capping, or manual reduction of unusually large lead-time values was performed.



The recorded lead times therefore represent calculated intervals from the supplied dataset.



Because the dataset contains Order Dates from 2024–2025 and Ship Dates extending into 2026–2030, the resulting lead times can be unusually large.



This limitation is explicitly documented in the research paper.



These values should therefore be interpreted as \*\*recorded dataset intervals\*\*, not independently verified real-world delivery durations.



\*\*Data Integrity Status: PASS\*\*



\---



\## 13. Repository Verification



The project repository was checked for the principal project components:



```text

app/

data/

images/

notebooks/

reports/

scripts/

videos/

.gitignore

RESEARCH\_PAPER\_VERIFICATION.md

FINAL\_QA\_REPORT.md

```



The repository contains the project dashboard, datasets, notebook, reports, reproducibility documentation, and supporting project materials.



Unrelated temporary files and unnecessary Python cache files are excluded through `.gitignore` where applicable.



\*\*Repository Organization Status: PASS\*\*



\---



\## 14. Final Deliverable Checklist



| Deliverable | Status |

|---|---|

| Processed dataset | PASS |

| Route analysis results | PASS |

| EDA notebook | PASS |

| Streamlit dashboard | PASS |

| Research Paper PDF | PASS |

| Executive Summary PDF | PASS |

| Executive Summary verification | PASS |

| Reproducibility script | PASS |

| Research Paper verification | PASS |

| Final QA report | PASS |

| Project Explanation Video | PENDING |

| Internship Experience \& Feedback Video | PENDING |

| Final submission links | PENDING |



The three items marked \*\*PENDING\*\* are final submission-stage deliverables and do not indicate an issue with the completed analytical work.



\---



\## 15. Final Quality Assessment



Based on the checks documented above:



\*\*Analytical Workflow: PASS\*\*



\*\*Data Consistency: PASS\*\*



\*\*Research Paper: PASS\*\*



\*\*Executive Summary: PASS\*\*



\*\*Dashboard: PASS\*\*



\*\*Reproducibility: PASS\*\*



\*\*Repository Organization: PASS\*\*



\*\*Overall Project QA Status: PASS — subject to completion of the remaining video and final submission-link tasks.\*\*



\---



\## 16. Final Statement



The Nassau Candy Shipping Analysis project has completed its principal analytical, reporting, dashboard, and reproducibility requirements.



The numerical results are derived from the supplied Nassau Candy Distributor dataset and the documented analytical workflow.



The project retains the recorded Order Date and Ship Date values without artificially modifying or capping the calculated Shipping Lead Time.



The reproducibility script, research-paper verification, executive-summary verification, and final QA documentation provide supporting evidence for the consistency and transparency of the completed analysis.

