# Hydrological Data and Processing Methodology

## 1. Study Area

Wimbleball Reservoir and the River Exe catchment in South West England were selected as the study area for this project. Wimbleball Reservoir plays an important role in public water supply, river flow regulation and drought management.

The availability of long-term hydrological records and publicly available water resources management information makes this catchment suitable for investigating reservoir operations, hydrological variability, drought risk and water supply reliability using Pywr.

## 2. Data Sources

Historical gauged daily flow (GDF) data were obtained from the UK National River Flow Archive (NRFA) for two gauging stations on the River Exe: Thorverton and Pixton.

These stations were selected to investigate hydrological variability across different catchment scales and examine the influence of reservoir operations on downstream river flows.

### 2.1. Gauging station characteristics

| Characteristic | Thorverton | Pixton |
|---|---:|---:|
| NRFA station ID | 45001 | 45009 |
| Catchment area (km²) | 600.9 | 159.7 |
| Start date | 1956-04-30 | 1966-04-28 |
| End date | 2025-09-30 | 2025-09-30 |
| Mean flow (m³/s) | 16.332 | 4.524 |
| Q95 (m³/s) | 2.050 | 0.803 |
| Base Flow Index (BFI) | 0.50 | 0.52 |
| Total daily records | 25,356 | 21,706 |
| Download date | 2026-12-29 | 2026-12-29 |

Mean flow, Q95 and BFI values were obtained from the NRFA station information.

### 2.2. Data sources and references

- [NRFA — Exe at Thorverton (45001)](https://nrfa.ceh.ac.uk/data/station/info/45001)
- [NRFA — Exe at Pixton (45009)](https://nrfa.ceh.ac.uk/data/station/info/45009)
- [NRFA — Data types and formats](https://nrfa.ceh.ac.uk/data/about-data/data-formats-types)

### 2.3. Data acquisition

The original CSV files must be downloaded from the NRFA website and placed in the `data/raw/` directory using the following filenames:

- `45001_gdf.csv`
- `45009_gdf.csv`

The original datasets are maintained separately from the processed datasets to preserve data integrity and traceability.

## 3. Data Quality Assessment

An automated data validation procedure was developed using Python and Pandas to assess the completeness, consistency and structural quality of both hydrological datasets.

The validation procedure included checking for invalid dates, duplicate records, missing dates, unexpected dates, missing discharge values, negative flows and chronological consistency.

### 3.1. Validation results

| Quality indicator | Thorverton | Pixton |
|---|---:|---:|
| Total records | 25,356 | 21,706 |
| Expected records | 25,356 | 21,706 |
| Missing dates | 0 | 0 |
| Duplicate dates | 0 | 0 |
| Invalid dates | 0 | 0 |
| Unexpected dates | 0 | 0 |
| Negative flows | 0 | 0 |
| Missing flow values | 1 | 0 |
| Estimated quality flags | 0 | 0 |
| Minimum flow (m³/s) | 0.421 | 0.083 |
| Maximum flow (m³/s) | 286.0 | 74.3 |
| Data completeness (%) | 99.996 | 100.000 |

Both datasets contain continuous daily records in chronological order. A single missing discharge observation was identified at Thorverton, while no missing observations were identified at Pixton.

### 3.2. Data quality flags

The original NRFA quality flags were retained during data import and processing.

| Flag | Description |
|---|---|
| Blank | No quality flag assigned |
| M | Missing observation |
| E | Estimated observation |

Missing discharge values were represented as NaN rather than zero to avoid introducing artificial low-flow conditions.

## 4. Missing Data Treatment

One missing discharge observation was identified at Thorverton on 30 September 2024.

River flows at both gauging stations were examined around the missing date to investigate the hydrological conditions and identify an appropriate gap-filling method.

Linear interpolation was selected for the baseline dataset because the missing observation was isolated, occurred during relatively high-flow conditions and represented a very small proportion of the historical record.

The missing discharge was estimated using the preceding and following observations.

| Date | Discharge (m³/s) | Status |
|---|---:|---|
| 2024-09-29 | 26.630 | Observed |
| 2024-09-30 | 27.115 | Interpolated |
| 2024-10-01 | 27.600 | Observed |

The original missing value and its NRFA quality flag were preserved. A separate gap-filled discharge column and a Boolean indicator were introduced to maintain the distinction between observed and interpolated values.

The interpolated discharge is an estimate and should not be regarded as a verified observation.

No missing-data treatment was required for the Pixton dataset.

## 5. Unit Conversion

The original NRFA discharge measurements are expressed in cubic metres per second (m³/s).

For consistency with the proposed reservoir water resources model, discharge values were converted into megalitres per day (ML/day), using a conversion factor of 86.4.

**Q (ML/day) = Q (m³/s) × 86.4**

The modelling framework will use the following units:

| Variable | Unit |
|---|---|
| River discharge | ML/day |
| Reservoir inflow | ML/day |
| Reservoir storage | ML |
| Water demand | ML/day |
| Reservoir releases | ML/day |
| Water supply deficit | ML/day |

Both the original and converted discharge values are retained in the processed datasets.

## 6. Data Processing Workflow

The hydrological data-processing workflow was developed using a modular Python structure to improve reproducibility, maintainability and scalability.

### 6.1. Python modules

| Script | Description |
|---|---|
| `inspect_data.py` | Inspects raw CSV structure and metadata |
| `load_data.py` | Imports NRFA discharge data and quality flags |
| `validate_data.py` | Performs hydrological data validation and quality checks |
| `process_data.py` | Handles isolated missing observations, converts discharge units and exports processed datasets |

### 6.2. Execution

After downloading the original datasets, run the following commands from the main project directory:

```
python src/inspect_data.py
python src/validate_data.py
python src/process_data.py
```

The processed datasets are automatically exported to the `data/processed/` directory.

- `45001_processed.csv`
- `45009_processed.csv`

### 6.3. Processed data structure

| Column | Description |
|---|---|
| `date` | Observation date |
| `flow_m3s` | Original discharge in m³/s |
| `quality_flag` | Original NRFA quality flag |
| `is_imputed` | Indicator of interpolated observations |
| `flow_m3s_filled` | Discharge after missing-data treatment |
| `flow_mld` | Processed discharge in ML/day |

The raw and processed datasets are excluded from the GitHub repository as a precaution regarding data redistribution permissions. Users can reproduce the processed datasets using the provided Python scripts and original NRFA data.

## 7. Limitations

Several limitations must be considered when using the selected hydrological datasets for reservoir modelling.

- River flows at both gauging stations are influenced by human activities, including reservoir operations and water abstractions.
- Low flows at Pixton have been significantly affected by Wimbleball Reservoir operations since 1979.
- Thorverton is an operational control point for releases from Wimbleball Reservoir.
- Observed river discharge cannot be directly interpreted as natural reservoir inflow without further hydrological assessment.
- Linear interpolation does not necessarily reproduce the actual hydrological response during the missing observation.
- The initial data validation procedure confirms structural consistency and completeness but does not constitute a comprehensive assessment of measurement uncertainty.

Further investigation will be required to establish an appropriate reservoir inflow estimation methodology and represent reservoir operating rules, environmental flow requirements and water demand.

The proposed Pywr model will be a simplified representation of the water resources system and will not be considered a validated operational model of Wimbleball Reservoir without sufficient operational data.

## 8. Data Acknowledgement

Acknowledgement: Data from the UK National River Flow Archive.

The hydrological datasets used in this project were obtained from the National River Flow Archive (NRFA), maintained by the UK Centre for Ecology & Hydrology (UKCEH).

Website: https://nrfa.ceh.ac.uk/

Data accessed on 29 December 2026.