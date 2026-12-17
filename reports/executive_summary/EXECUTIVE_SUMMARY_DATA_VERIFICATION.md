\# Executive Summary Data Verification



\## Purpose



This document verifies the key numerical results reported in the Nassau Candy Executive Summary against the finalized project analysis and documented analytical workflow.



The Executive Summary uses results derived from the supplied Nassau Candy Distributor dataset. No numerical values have been manually altered to improve or reduce reported performance.



\## Dataset and Scope Verification



| Metric | Executive Summary Value | Verification Status |

|---|---:|---|

| Shipment Records | 4,130 | Verified |

| Unique Orders | 3,462 | Verified |

| Factories | 5 | Verified |

| States/Provinces | 57 | Verified |

| Customer Regions | 4 | Verified |

| Shipping Modes | 4 | Verified |

| Factory-to-State Routes | 159 | Verified |

| Factory-to-Region Routes | 18 | Verified |



\## Shipping Lead Time Verification



| Metric | Value | Verification Status |

|---|---:|---|

| Mean Recorded Lead Time | 1,366.01 days | Verified |

| Minimum Recorded Lead Time | 613 days | Verified |

| Median Recorded Lead Time | 1,361 days | Verified |

| 75th Percentile | 1,598 days | Verified |

| Maximum Recorded Lead Time | 1,965 days | Verified |



The Shipping Lead Time is calculated from the recorded Order Date and Ship Date values in the supplied dataset.



\## Regional Findings Verification



The Executive Summary reports the following unique-order regional results:



| Region | Unique Orders | Average Recorded Lead Time |

|---|---:|---:|

| Pacific | 1,104 | 1,382.74 days |

| Atlantic | 994 | 1,373.10 days |

| Interior | 823 | 1,349.29 days |

| Gulf | 541 | 1,344.42 days |



The statement that the Pacific region had the highest unique-order volume is therefore supported by the finalized analysis.



\## Shipping Mode Verification



| Ship Mode | Unique Orders | Average Recorded Lead Time |

|---|---:|---:|

| Standard Class | 2,048 | 1,354.83 days |

| Second Class | 667 | 1,372.39 days |

| First Class | 548 | 1,385.60 days |

| Same Day | 199 | 1,405.35 days |



The Executive Summary correctly identifies Standard Class as having the lowest average recorded lead time and Same Day as having the highest among the four modes.



These values describe recorded dataset intervals and should not be interpreted as verified real-world delivery durations.



\## Route Efficiency Verification



The route-level analysis contains 159 factory-to-state routes.



The highest-performing recorded route was:



\*\*Wicked Choccy's → Montana\*\*

\- Route Volume: 2 shipment records

\- Average Recorded Lead Time: 704 days

\- Route Efficiency Score: 100



The lowest-performing recorded route was:



\*\*Secret Factory → Kentucky\*\*

\- Route Volume: 2 shipment records

\- Average Recorded Lead Time: 1,888 days

\- Route Efficiency Score: 0



The Executive Summary reports these routes consistently with the finalized route analysis.



\## KPI Verification



The project uses the following route-performance indicators:



\- Shipping Lead Time

\- Average Lead Time

\- Route Volume

\- Delay Frequency

\- Route Efficiency Score



The delay threshold used in the analysis is the 75th percentile of recorded Shipping Lead Time:



\*\*1,598 days\*\*



The Route Efficiency Score is normalized to a 0–100 scale.



\## Data Integrity and Limitation



The analysis retains the recorded Order Date and Ship Date values supplied in the original dataset. The dates and resulting lead times were not artificially modified, capped, or shortened.



The unusually large lead-time values therefore represent recorded dataset intervals. They are not independently verified real-world delivery durations.



The Executive Summary communicates this limitation so that the numerical findings are interpreted appropriately.



\## Reproducibility Statement



The numerical results reported in the Executive Summary are derived from the supplied Nassau Candy Distributor dataset and the documented analytical workflow.



The Executive Summary is intended to remain consistent with the finalized research paper, processed dataset, route analysis results, and Streamlit dashboard.



Further project-wide reproducibility and final quality checks are documented through:



\- `scripts/compute\_research\_metrics.py`

\- `RESEARCH\_PAPER\_VERIFICATION.md`

\- `FINAL\_QA\_REPORT.md`



\## Verification Status



\*\*Executive Summary numerical verification: PASSED\*\*



The reported dataset scope, shipping lead-time statistics, regional findings, shipping-mode results, route-efficiency examples, and KPI definitions are consistent with the finalized Nassau Candy project analysis.

