
 YOUR TEMPLATE STARTS HERE 

Specific discipline examples of this file: Economics


# DATASET NAME: Dataset for: Testing the Trade-off: The Phillips Curve in the First Quarter of the 21st Century  

## BASIC INFORMATION

Author(s):  
 First name, last name, ORCID;  
First name, last name, ORCID 
Main contact:  email@example.cz (mailto:email@example.cz)  
Dataset license:  CC-BY 4.0   
README version:  _README_v1-0   
PID:  https://doi.org/xxxxxxxx (https://doi.org/xxxxxxxx)  
Project website:  https://bestproject.cz (https://bestproject.cz)

---

## DESCRIPTION

### Brief Description

This dataset contains monthly data needed to verify the validity of the Phillips curve in the European Union. The dataset contains a time series of unemployment and price levels for the 27 EU member states (as of July 13, 2026) for the period 2000 to 2025.

### Research Context

The aim of the research is to test the validity of the Phillips curve as one of the best-known macroeconomic concepts on real data. According to macroeconomic theory, the Phillips curve serves as a crucial decision-making framework for monetary and fiscal policymakers, as it helps explain the relationship between the labor market dynamics and price stability. However, a fundamental research question remains whether this theoretical relationship holds empirically in contemporary economies.   


---

## DATASET/COLLECTION CONTENTS

### Directory Structure

- _README_v1-0 : This file
- data/
  - raw/ : Original, unprocessed data, unempl.csv, CPI_INF.csv
  - processed/ : Processed data, dataset01_processed.csv
  - final/ : Final data for analysis, dataset02_final.csv
- documentation/ : Additional documentation
- graphs/: Graphs form the publication 
- results/ : Analysis results
- scripts/ : Processing scripts, do-files (STATA)  
 

### File Descriptions
  

- unempl.csv
- Description: Unemployment rate - monthly data is a dataset with series on a monthly basis. Unemployed persons are all persons 15 to 74 years of age who were not employed during the reference week, had actively sought work during the past four weeks and were ready to begin working immediately or within two weeks. The unemployment rate is the number of people unemployed as a percentage of the labour force. The labour force is the total number of people employed and unemployed.         
- Instructions for use: Import the data into your preferred statistical software (no special instructions required). 

- CPI_INF.csv
- Description: The Harmonised Index of Consumer Prices (HICP) gives comparable measures of inflation for the countries and country groups for which it is produced. It is a macroeconomic indicator that measures the change over time of the prices of consumer goods and services acquired by households. 
- Instructions for use: Import the data into your preferred statistical software (no special instructions required). 

 

---

## DATA STRUCTURE

### Encoding

Text file encoding: UTF-8  
CSV delimiter: comma (,)  
Decimal separator: period (.)  


### Variable Descriptions

  
- TIME, Date/Period, month (YYYY-MM)
- Time period identifier
- Range: 20000-01 to 2024-12
- Source: Eurostat
- CNTRY_CDE, Categorical/String, ISO 3166-1 alpha 2
- Country/entity identifier according to ISO 2 codes
- Example: CZ, DE, FR etc.
- Source: Eurostat
- CPI_INF, Numeric (Rate), % YoY 
- Consumer price inflation rate
- Range: -1.5 % to 18.0 %
- Source: Eurostat (code: prc_hicp_midx)
- UNEMP, Numeric (Rate), % of labor force
- Harmonized unemployment rate
- Range: 1.8 % to 9.5 %
- Source: Eurostat (code: une_rt_m)
- D_COVID, binary (dummy), 0/1
- Pandemic shock dummy variable
- Range: 1 for 2020-03 to 2021-06, else 0 
- Source: Author’s construct
 

### Special Values

In the raw datasets retrieved from Eurostat, missing observations and unavailable data points are structurally represented by a colon ( :), which is the official standard of the European Statistical System. For certain periods or specific regions where data might be confidential or statistically unreliable, this symbol may be accompanied by secondary flags (such as “: u” for low reliability or “: c” for confidentiality). 
No values representing infinity are present in the official Eurostat consumer price index (CPI) or unemployment rate series. 
To ensure econometric compatibility, all textual representations of missing observations from Eurostat (e.g., colons) were programmatically converted into STATA’s numeric missing value indicators (system missing “.” and extended missing “.u” for unreliable data). The estimation commands in STATA automatically handle these indicators via listwise deletion, ensuring that incomplete observations are excluded from the regressions analysis without biasing the ordinary least squares (OLS) estimator. 
---

## METHODOLOGY-PROVENANCE

### Collection/Creation of Data

- Collection date:  from 20260710 to 20260712 
- Collection location:  online 
- Tools for collection:  Eurostat database

- Original data:
The dataset described in this README consists of secondary macroeconomic time series from Eurostat, the statistical office of the European Union. Specifically, two primary indicators are utilized: (i) Unemployment rate:Measured as the total unemployment rate (percentage of the economically active population, age 15-74, seasonally adjusted data). Eurostat Dataset Code: une_rt_m. (ii) Harmonized Index of Consumer Prices (HICP): Used to measure the inflation rate (annual rate of change, all items). Eurostat Dataset Code: prc_hicp_midx.  


- Method of collection/production:

The data were not primarily collected by the author; instead, they were compiled from official European administrative and survey sources managed by Eurostat.

For the purpose of this research, the data were programmatically extracted directly from the Eurostat API using the statistical software STATA in July 2026. The raw data were subsequently transformed into a unified time-series format, aligned by time period and country codes, and cleaned of missing observations prior to the econometric estimation. 


---

## DATA PROCESSING

### Processing

Data processing involved cleaning and harmonizing raw macroeconomic series from Eurostat into a balanced panel structure indexed by country and time. All nominal price indices were converted into annualized year-on-year inflation rates using log differences, while missing observations and seasonal components were adjusted where appropriate. Finally, external supply shock indicators and pandemic dummy variables were merged to prepare the dataset for econometric estimation. 

### Method of Data Processing 

- STATA, 19.5  
Stata is a general-purpose statistical and econometric software package designed for data management, statistical analysis, graphics, and econometric modeling.  

 

### Data Completeness

The data sourced from Eurostat are of high institutional quality, as they follow a strictly harmonized European methodology. However, to ensure econometric validity, a rigorous data integrity check was performed before running the regression. 
First, the dataset was checked for completeness and balanced structure. Missing values represented by colons ( : ) in the raw Eurostat files due to historical data gaps or lower reliability in earlier periods were programmatically identified. These incomplete observations were excluded using listwise deletion, ensuring that only periods with fully available pairs of inflation and unemployment data were included in the estimation. 



---

## REUSE

### License and Terms of Use

In general, Eurostat supports free re-use of data. The content of the Eurostat websites, which is owned by the European Union, is licensed under the Creative Commons Attribution 4.0 International (CC BY 4.0)  license. The official copyright notice and detailed conditions of use can be found at: https://ec.europa.eu/eurostat/help/copyright-notice 

In accordance with these institutional guidelines, the processed dataset shared alongside this README is also distributed under the same Creative Commons Attribution 4.0 International (CC BY 4.0) license. 


### Restrictions and Recommendations

There are no additional restrictions for use.

---

## ETHICS AND DATA PROTECTION.

Informed consent from participants was not required for this study. The research relies exclusively on secondary, aggregated macroeconomic time series provided publicly by Eurostat. The data contain no individual-level observations, personal data, or identifiable human subjects, thereby exempting this study from institutional review board (IRB) approval and informed consent requirements. 

---

## ACKNOWLEDGEMENTS

This README was based on the template/examples authored by the ** Collective of Data Stewards of the Czech Data Stewards Community (https://github.com/Czech-Data-Steward-Community/README_FILES/blob/main/Collective_datastewards.md)** and is licensed under a  Creative Commons Attribution 4.0 International License (CC BY 4.0) (https://creativecommons.org/licenses/by/4.0/).

---

## README FILE CHANGE HISTORY

_README_v1-0 (YYYYMMDD)` Initial publication of the dataset.  

 

