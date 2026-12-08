 YOUR TEMPLATE STARTS HERE 

Specific discipline examples of this file: Forestry and Wood Sciences


# DATASET NAME: Dataset of Forest Growing Stock and Climatic Variables across Selected Locations in the Czech Republic

## BASIC INFORMATION

Author(s):  
Jan, Fiala, https://orcid.org/0000-0000-0000-0000 

Main contact: fiala@example.cz
Dataset license: [CC-BY 4.0]  
README version: [_README_v1-0]  
PID: [https://doi.org/xxxxxxxx](https://doi.org/xxxxxxxx)  
Project website: [https://bestproject.cz](https://bestproject.cz)

---

## DESCRIPTION

### Brief Description

This dataset comprises tabular data on forest growing stock and associated climatic variables for selected locations across the Czech Republic. Each record represents a forest site and includes variables describing forest stand characteristics, environmental conditions, and relevant climatic indicators. It is intended to support analyses of forest vegetation zones (vegetation tiers) and to investigate the effects of drought and other climatic factors on forest ecosystems. The dataset may also facilitate the development and validation of models assessing forest growth, productivity, and vulnerability under changing climatic conditions.

### Research Context

The dataset was produced as part of a research project investigating the relationships among forest growing stock, site characteristics, and climatic conditions across the Czech Republic. The primary objective of the project was to quantify the influence of climatic factors, particularly drought and long-term climate variability, on forest productivity and the spatial distribution of forest vegetation tiers. The research was intended to improve the understanding of climate-forest interactions by integrating forest inventory and environmental data to identify key drivers of forest ecosystem dynamics. The project aimed to support the development and validation of predictive models for assessing forest resilience, forecasting the impacts of future climate change, and informing evidence-based strategies for sustainable forest management and adaptation. 

### Related Publications

> List of publications (articles and data) where the data were used or presented, or if they are relevant to understanding the dataset.
Article: Fiala, J., & Modra, E. (2025). Forest growing stock and climatic conditions across selected locations in the Czech Republic: Example data. Example Journal of Forest Research, 1(1), 1–10. https://doi.org/10.0000/example-forest-climate-2025 
Methodology instructions: Fiala, J. (2024). Assessing forest vegetation tiers and drought exposure: A fictional methodology guide. Example Forest Ecology Methods, 1(1), 1–8. https://doi.org/10.0000/example-forest-methods-2024 


---

## DATASET/COLLECTION CONTENTS

### Directory Structure
The directory structure organizes the original forest inventory, site, and climate data separately from their processed versions. The final folder contains the combined analysis-ready data, while documentation describes the variables and methods, and separate folders hold analysis outputs and processing scripts.
- data/
  - raw/ : Original, unprocessed data
	- forest_inventory/
	- climate/
	- site_information/
  - processed/ : Processed data
  - final/ : Final data for analysis
- _README_v1-0 : This file
- documentation/ : Additional documentation
	- methods/
	- data_dictionary/
- results/ : Analysis results
- scripts/ : Processing scripts  

### File Descriptions
  
File name: forest_growing_stock.csv
Description: Growing stock and forest stand characteristics for each study site.
Instructions for use: Use the site identifier to link records with the climate and site information.

File name: climatic_variables.csv
Description: Climatic indicators associated with the selected forest locations.
Instructions for use: Match records to forest data using the site identifier.

File name: site_information.csv
Description: Site identifiers and available location or forest vegetation-tier information.
Instructions for use: Use this file to interpret or group the sites in analyses.

---

## DATA STRUCTURE

### Encoding

Text file encoding: UTF-8  
CSV delimiter: semicolon (;) 
Decimal separator: period (.) 

### Variable Descriptions

Variable: site_id
Type: Text
Unit: Not applicable
Description: Unique identifier for each forest site.
Examples / value range: S01, S02
Variable: vegetation_tier
Type: Category
Unit: Not applicable
Description: Forest vegetation tier assigned to the site.
Examples / value range: Use the categories present in the dataset.
Variable: growing_stock
Type: Numeric
Unit: m³/ha
Description: Forest growing stock per unit area.
Examples / value range: 100–600
Variable: stand_age
Type: Numeric
Unit: years
Description: Age of the forest stand, if recorded.
Examples / value range: 20–180
Variable: mean_annual_temperature
Type: Numeric
Unit: °C
Description: Mean annual temperature associated with the site.
Examples / value range: 4–12

### Special Values

Missing values are represented as NA. Numeric variables do not contain placeholder values; all unavailable observations are consistently encoded as NA.

Czech diacritical characters in place names have been transliterated to their unaccented equivalents to improve compatibility across software environments (e.g., Ř → R, Č → C, Ž → Z). Users should take this normalization into account when matching the data with external geographic or administrative datasets.

---

## METHODOLOGY-PROVENANCE

### Collection/Creation of Data

> Describe how the data were obtained: methods, tools, time period, collection location, etc.

Forest inventory data were collected from permanent sampling plots using standard forestry field methods. Tree species composition, diameter at breast height (DBH), tree height, and stand density were measured using diameter tapes or calipers, laser or ultrasonic hypsometers, and handheld GNSS receivers to record plot locations. Stand-level metrics, including growing stock, were subsequently calculated from the field measurements according to established forest inventory procedures. 

Collection date: 20190115–20241215
Collection location: Permanent sampling plots in the Šumava region, Vysočina, and South Moravian Region, Czech Republic
Tools for collection: Haglöf Mantax Blue calipers for tree diameter; Haglöf Vertex IV hypsometer for tree height; Garmin GPSMAP 64s handheld GNSS receiver for plot coordinates.
Measurements: Tree species, DBH, tree height, stand density, and calculated growing stock.


- Original data:

> Describe the original data including DOI, if available

Climatic variables were acquired from the Czech Hydrometeorological Institute (ČHMÚ) and spatially associated with each sampling location. DOI: Not available.

- Method of collection/production:

> Describe the method of data collection/creation

Forest inventory data were collected from permanent sampling plots using standard forestry field methods. Tree species composition, diameter at breast height (DBH), tree height, and stand density were measured using diameter tapes or calipers, laser or ultrasonic hypsometers, and handheld GNSS receivers to record plot locations. Stand-level metrics, including growing stock, were subsequently calculated from the field measurements according to established forest inventory procedures. 

---

## DATA PROCESSING

### Processing

Tree species, DBH, tree height, and stand-density measurements from the permanent sampling plots were compiled into tabular records. Growing stock and other stand-level metrics were calculated from these measurements using established forest inventory procedures. The inventory data were then linked to climatic records by site and formatted for analysis.
### Method of Data Processing
Microsoft Excel 365
Organization and initial review of the forest inventory and climatic data.
R, version 4.3.1
Data checks, linkage of inventory and climatic records by site, calculation of derived stand-level metrics, and preparation of analysis-ready tables.
QGIS, version 3.34
Review of plot locations and spatial matching of site records, if used.
### Data Completeness


The dataset was reviewed for completeness and consistency before publication. Quality-control procedures included checks for duplicate records, missing values, invalid data types, inconsistent units, and values outside expected ecological or climatic ranges. Spatial coordinates and site identifiers were checked for internal consistency, and the linkage between forest inventory records and climatic variables was verified. 

Data integrity was verified by ensuring that all records contained unique site identifiers, mandatory variables were present, and data types matched the predefined schema. 
Several records contain exceptionally high growing-stock values representing mature forest stands. These values were verified during quality control and should not be interpreted as data-entry errors.
Some records may remain incomplete because of unavailable field measurements or gaps in the source climatic data; these limitations should be considered when interpreting the results. Missing observations are represented as NA, and no values were imputed.

---

## REUSE

### License and Terms of Use

This dataset is licensed under the Creative Commons Attribution 4.0 International (CC BY 4.0) license.
Copyright © 2026 Jan Fiala.

You are free to share, copy, redistribute, adapt, and build upon the material for any purpose, including commercial use, provided that appropriate credit is given to the original authors, a link to the license is provided, and any modifications are indicated.
License details: https://creativecommons.org/licenses/by/4.0/

### Restrictions and Recommendations


No additional restrictions apply beyond those specified by the CC BY 4.0 license. Users are encouraged to acknowledge the dataset in publications, preserve the accompanying metadata when redistributing the data, and indicate any modifications made to the original dataset.

Users are encouraged to verify the compatibility of spatial reference systems, environmental variable definitions, and measurement units before integrating the dataset with other data sources. 

### Software and Hardware Requirements

> Describe the software and tools required to work with the data.

Software: Spreadsheet or CSV-compatible software to view the tabular data. R (version 4.3.1) may be used to reproduce analyses, and GIS software such as QGIS (version 3.34) may be used if spatial analysis is needed.

Hardware: A standard computer with sufficient storage for the data files. A computer capable of running GIS software is needed only for spatial analysis.

---

## PROPOSED CITATION
Fiala, J. (2026). Dataset of Forest Growing Stock and Climatic Variables across Selected Locations in the Czech Republic (Version 1.0) [Data set]. Zenodo. https://doi.org/00000

---

## ETHICS AND DATA PROTECTION

Not applicable.

---

## ACKNOWLEDGEMENTS

This README was based on the template/examples authored by the **[Collective of Data Stewards of the Czech Data Stewards Community](https://github.com/Czech-Data-Steward-Community/README_FILES/blob/main/Collective_datastewards.md)** and is licensed under a [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

---

## README FILE CHANGE HISTORY

_README_v1-0 (20260315) Initial publication of the dataset.

_README_v1-1 (20261130) Expanded the README with file descriptions, variable definitions, collection methods, and data processing information.



