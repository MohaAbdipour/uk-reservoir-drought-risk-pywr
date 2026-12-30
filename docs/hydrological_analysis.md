# Exploratory Hydrological Analysis of the River Exe

## 1. Introduction

This assessment compares daily mean flows on the River Exe at Thorverton (45001) and Pixton (45009). It examines how low flows differ between the two stations after allowing for catchment area and considers the suitability of the records for modelling drought risk at Wimbleball Reservoir.

The flow equalled or exceeded on 95% of days (Q95) was higher at Thorverton. When expressed per square kilometre of catchment, **Q95 was 49% higher at Pixton**. Both records reflect the effects of river regulation. Estimating natural inflows to Wimbleball Reservoir will therefore require a separate assessment.

## 2. Historical river flow analysis

The National River Flow Archive (NRFA) records cover 30 April 1956 to 30 September 2025 at Thorverton and 28 April 1966 to 30 September 2025 at Pixton. Both stations recorded their lowest daily mean flows during the 1975–76 drought, six days apart in August 1976.

![Daily mean flows at Thorverton and Pixton, showing the August 1976 minima](../figures/historical_daily_flows_log.png)

*Figure 1. Daily mean discharge over the full record at each station. The logarithmic scale highlights differences at low flows. Shading covers the calendar years 1975 and 1976. The dashed line marks 1978, the year impoundment began at Wimbleball Reservoir.*

**Table 1. Extreme daily mean flows over each station’s full record**

| Station | Minimum (m³/s) | Date of minimum | Maximum (m³/s) | Date of maximum |
|---|---:|---|---:|---|
| Thorverton | 0.421 | 27 Aug 1976 | 286.0 | 4 Dec 1960 |
| Pixton | 0.083 | 21 Aug 1976 | 74.3 | 22 Dec 2012 |

The highest daily mean flow at Thorverton occurred in December 1960, before monitoring began at Pixton. Restricting the comparison to dates available at both stations reduces the Thorverton maximum from 286 to 254 m³/s. The minimum at each station remains unchanged.

## 3. Descriptive hydrological statistics

The common period covers 59 water years from 1 October 1966 to 30 September 2025. Of the 21,550 days in this period, **21,549 had recorded flows at both stations**.

The only missing observation was at Thorverton on 30 September 2024. Figure 1 uses a linearly interpolated value of 27.115 m³/s for that date. The comparative statistics and flow duration curves exclude the date at both stations to ensure a like-for-like comparison. The [data processing methodology](data_methodology.md) describes the quality checks and interpolation procedure.

**Table 2. Daily flow statistics for the common period, October 1966 to September 2025**

| Statistic | Thorverton | Pixton |
|---|---:|---:|
| Mean | 16.348 | 4.541 |
| Standard deviation | 19.370 | 5.172 |
| Minimum | 0.421 | 0.083 |
| Maximum | 254.000 | 74.300 |
| Q5 | 54.292 | 14.800 |
| Q10 | 39.800 | 10.900 |
| Q50 (median) | 8.890 | 2.500 |
| Q90 | 2.557 | 0.979 |
| Q95 | 2.030 | 0.804 |
| Q99 | 1.393 | 0.411 |
| Coefficient of variation (%) | 118.481 | 113.912 |

*All values are in m³/s except the coefficient of variation.*

At both stations, mean discharge was approximately 1.8 times the median. High flows raise the long-term mean, which makes it a poor indicator of the flow available during dry periods.

## 4. Flow duration curves

A flow duration curve shows the percentage of days on which discharge equalled or exceeded a given value. Q95, for example, is the flow equalled or exceeded on approximately 95% of days. The analysis used the fifth percentile of the paired daily observations to estimate Q95.

![Flow duration curves showing a higher Q95 at Thorverton than at Pixton](../figures/flow_duration_curves.png)

*Figure 2. Flow duration curves for the common period. The markers indicate Q95 at each station.*

Q95 was 2.030 m³/s at Thorverton and 0.804 m³/s at Pixton. The catchment upstream of Thorverton is 3.76 times the area of the Pixton catchment. The corresponding ratio for Q95 was 2.52.

## 5. Normalised flow duration curves

Specific discharge expresses river flow per unit of contributing catchment area. Daily mean discharge in m³/s was converted to L/s and divided by the catchment area upstream of each gauge.

**Specific discharge (L/s/km²) = 1,000 × daily mean discharge (m³/s) ÷ catchment area (km²)**

**Table 3. Catchment areas and specific discharge for the common period**

| Station | Catchment area (km²) | Mean | Q5 | Q50 | Q95 | Q99 |
|---|---:|---:|---:|---:|---:|---:|
| Thorverton | 600.9 | 27.206 | 90.351 | 14.794 | 3.378 | 2.319 |
| Pixton | 159.7 | 28.432 | 92.674 | 15.654 | 5.034 | 2.574 |

*Mean and percentile flows are in L/s/km².*

![Area-normalised flow duration curves showing the separation between the stations around Q95](../figures/normalised_flow_duration_curves.png)

*Figure 3. Specific discharge at Thorverton and Pixton for the common period. The markers indicate specific Q95.*

## 6. Hydrological interpretation

The normalised curves are similar at high flows. At Q5, specific discharge at Pixton exceeded that at Thorverton by 2.6%. The difference widened to **49% at Q95** (5.034 compared with 3.378 L/s/km²) and narrowed to **11% at Q99**.

The NRFA identifies Thorverton as a control point for releases from Wimbleball Reservoir. The [Pixton station record](https://nrfa.ceh.ac.uk/data/station/info/45009) indicates that reservoir operations significantly affected low flows at the station after 1979. Reservoir releases may help explain the separation between the curves. Differences in rainfall, groundwater contributions and abstraction may also affect the comparison.

A comparison of low-flow duration and frequency before and after impoundment would help assess how the flow regime has changed. At Pixton, the short record before impoundment includes the severe 1975–76 drought. This limits the extent to which any subsequent change can be attributed to reservoir operations alone.

## 7. Limitations

- **Drought duration.** Flow duration curves show the proportion of days below a threshold but omit their sequence. A prolonged period of low flow can draw down reservoir storage more than the same number of isolated low-flow days. The next stage should examine consecutive low-flow days and cumulative flow deficits.
- **Reservoir inflows.** Both gauges measure regulated river flows. Using either series directly as natural inflow could lead to double counting if the proposed Pywr model also simulates reservoir releases.
- **Water supply reliability.** Q95 describes historical river flows. Estimating the proportion of days on which demand can be met requires a daily water balance that accounts for inflows, available storage, demand, environmental flows and operating rules.

## 8. Data acknowledgement

Acknowledgement: Data from the UK National River Flow Archive

Gauged daily flow records downloaded on 29 December 2026.

- [Exe at Thorverton – NRFA station 45001](https://nrfa.ceh.ac.uk/data/station/info/45001)
- [Exe at Pixton – NRFA station 45009](https://nrfa.ceh.ac.uk/data/station/info/45009)
- [NRFA – Derived flow statistics](https://nrfa.ceh.ac.uk/data/about-data/daily-flow-data/derived-flow-statistics)

[analyse_flows.py](../src/analyse_flows.py) produces the historical hydrographs. [flow_statistics.py](../src/flow_statistics.py) calculates the descriptive statistics and produces both sets of flow duration curves.
