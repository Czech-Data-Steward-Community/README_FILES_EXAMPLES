
YOUR TEMPLATE STARTS HERE 

Specific discipline examples of this file: Experimental Botany


# DATASET NAME: Dataset of Spring Wheat Growth, Physiology, and Yield under Drought Stress and Different Irrigation Regimes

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

This dataset comprises tabular data and field photographs from an experiment investigating the effects of drought stress on the growth, physiology, and yield of spring wheat under different irrigation regimes. The tabular data include plot-level measurements of plant morphological and physiological traits, yield components, soil characteristics, and associated meteorological variables, while the accompanying images document plant development and canopy condition throughout the growing season. The dataset is intended to support research on plant responses to water deficit, the evaluation of drought tolerance among wheat cultivars, and the development of models for crop phenotyping and yield prediction under changing climatic conditions.

### Research Context

The dataset was produced as part of a field phenotyping study investigating the response of spring wheat (Triticum aestivum L.) cultivars to drought stress under contrasting irrigation regimes. The primary objective of the project was to quantify the effects of water deficit on plant growth, physiological performance, and grain yield, and to identify traits associated with drought tolerance throughout the growing season. In addition to conventional field measurements, repeated photographic documentation of experimental plots was collected to evaluate the potential of image-based phenotyping for monitoring crop development and detecting early symptoms of drought stress. The research was intended to determine whether morphological, physiological, and image-derived traits could improve the prediction of yield under water-limited conditions and support the selection of drought-resilient wheat cultivars for sustainable agricultural production.

### Related Publications

> List of publications (articles and data) where the data were used or presented, or if they are relevant to understanding the dataset.
Article: Fiala, J., & Moudra, B. (2025). Spring wheat responses to drought under contrasting irrigation regimes: Example field data. Example Journal of Crop Science, 1(1), 1–10. https://doi.org/10.0000/example-wheat-drought-2025
Methodology instructions: Fiala, J. (2024). Measuring wheat growth, physiology, and yield under water deficit: A fictional field protocol. Example Methods in Agronomy, 1(1), 1–8. https://doi.org/10.0000/example-wheat-protocol-2024


---

## DATASET/COLLECTION CONTENTS

### Directory Structure
The directory structure separates the original data collected during the field experiment from processed and analysis-ready files. It also groups the plant measurements, soil and meteorological data, and photographs documenting crop development, with documentation, analysis results, and scripts provided in separate folders.
- data/
  - raw/ : Original, unprocessed data
	- plot_measurements/
	- soil/
	- meteorological/
	- photographs/
  - processed/ : Processed data
  - final/ : Final data for analysis
- _README_v1-0 : This file
- documentation/ : Additional documentation
	- methods/
- results/ : Analysis results
- scripts/ : Processing scripts  

### File Descriptions
  
File name: wheat_plot_measurements.csv
Description: Plot-level plant growth, physiological traits, and yield components.
Instructions for use: Use the plot identifier to link records with the soil and meteorological data.

File name: soil_characteristics.csv
Description: Soil measurements for the experimental plots or sites.
Instructions for use: Match records to the plant measurements using the plot or site identifier.

File name: meteorological_data.csv
Description: Weather variables recorded during the growing season.
Instructions for use: Use the date and site information to relate weather conditions to crop measurements.

Directory: photographs/
Description: Field photographs documenting crop development and canopy condition.
Instructions for use: Use the image filenames or accompanying metadata to identify dates, plots, or treatments.

---

## DATA STRUCTURE

### Encoding

Text file encoding: UTF-8  
CSV delimiter: semicolon (;) 
Decimal separator: period (.) 

### Variable Descriptions

> List the variables of the data. Include the variable name, data type, unit (if relevant), a brief description, and examples or value ranges where applicable.

Variable: plot_id
Type: Text
Unit: Not applicable
Description: Unique identifier for each experimental plot.
Examples / value range: P01, P02
Variable: cultivar
Type: Category
Unit: Not applicable
Description: Spring wheat cultivar grown in the plot.
Examples / value range: Cultivar_A, Cultivar_B
Variable: irrigation_regime
Type: Category
Unit: Not applicable
Description: Irrigation treatment applied to the plot.
Examples / value range: Rainfed, Irrigated
Variable: plant_height
Type: Numeric
Unit: cm
Description: Plant height measured in the plot.
Examples / value range: 45–110
Variable: grain_yield
Type: Numeric
Unit: kg/ha
Description: Grain yield recorded for the plot.
Examples / value range: 1,000–8,000

### Special Values

> Explain how special values are represented in the data, such as missing data, unknown values, infinity, etc. Specify which concrete values or codes are used for these purposes.

Missing numerical observations are represented as NA. Plots that failed to establish due to poor germination are assigned the code PLOT_FAIL, and no subsequent measurements are reported for these experimental units. Physiological measurements below the detection limit of the instrument are recorded as BDL (Below Detection Limit).

---

## METHODOLOGY-PROVENANCE

### Collection/Creation of Data

Spring wheat was grown in a randomized complete block experiment at a field site near Brno, Czech Republic. The experiment included four irrigation treatments, each applied to three independent plots, for a total of 12 plots. Measurements were collected at key phenological stages. At maturity, grain yield and yield components were determined using standard agronomic procedures. High-resolution RGB photographs of each plot were taken under standardized lighting and linked to plot identifiers.
Collection date: 20230410–20230825
Collection location: Experimental field near Brno, South Moravian Region, Czech Republic
Tools for collection: Measuring pole for plant height; Konica Minolta SPAD-502 Plus chlorophyll meter; handheld Fluke 62 MAX infrared thermometer for canopy temperature; FieldScout TDR 150 probe for soil moisture; Canon EOS 250D camera for plot photographs.
Experimental design: Randomized complete block design; four irrigation treatments and three independent plots per treatment.
Measurements: Plant height, leaf chlorophyll content, canopy temperature, soil moisture, grain yield, yield components, and plot-level RGB images.

- Original data:

> Describe the original data including DOI, if available

Daily gridded meteorological data used to characterize environmental conditions at the experimental sites were obtained from the Copernicus Climate Change Service (C3S) ERA5-Land reanalysis dataset. DOI: 10.24381/cds.e2161bac.

- Method of collection/production:

> Describe the method of data collection/creation

The experiment was conducted using a randomized complete block design with four irrigation treatments, each applied to three independent experimental plots. Spring wheat was grown under field conditions, and measurements were collected at key phenological stages throughout the growing season. Plant height was measured using a measuring pole, leaf chlorophyll content was determined with a SPAD-502 Plus chlorophyll meter, canopy temperature was recorded using a handheld infrared thermometer, and soil moisture was measured with a time-domain reflectometry (TDR) probe. High-resolution RGB images of each experimental plot were acquired using a digital camera under standardized lighting conditions and linked to the corresponding plot identifiers. At maturity, grain yield and yield components were determined following standard agronomic procedures, and all measurements were compiled into a single tabular dataset with associated image files.

---

## DATA PROCESSING

### Processing
Measurements collected at the 12 experimental plots were compiled into a tabular dataset. Records were organized by plot identifier and measurement stage, and the plot photographs were linked to their corresponding identifiers. The data were formatted for analysis of plant traits, soil moisture, yield, and yield components.

### Method of Data Processing
Microsoft Excel 365
Organization and initial review of plot measurements and associated records.
R, version 4.3.1
Data checks, organization of measurements by plot and phenological stage, preparation of analysis-ready tables, and linkage of image records to plot identifiers.
### Data Completeness

The dataset was reviewed for completeness and consistency before publication. Data integrity was verified by confirming that all experimental plots contained the expected number of observations at each sampling time point and that no records were duplicated or lost. Missing observations are represented as NA, while PLOT_FAIL and BDL indicate failed plot establishment and measurements below the instrument detection limit, respectively. Quality-control procedures included verification of valid ranges for all physiological and agronomic variables. 

During image acquisition, a plot identification card displaying the plot ID was placed within the camera's field of view to minimize the risk of image misidentification. Image files were then checked to ensure that each photograph was correctly linked to its corresponding plot identifier and observation date. A small number of image records are unavailable due to adverse weather conditions that prevented image acquisition during scheduled field visit.

---

## REUSE

### License and Terms of Use

The tabular data are licensed under the Creative Commons Attribution 4.0 International (CC BY 4.0) license. The accompanying field photographs are licensed under the Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0) license. The photographs may be used for research, educational, and non-commercial purposes, provided appropriate attribution is given to the original authors.
Link to license details:
Tabular data (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/
Field photographs (CC BY-NC 4.0): https://creativecommons.org/licenses/by-nc/4.0/

### Restrictions and Recommendations

The dataset may be freely used in accordance with the applicable license terms. Users are encouraged to preserve the original plot identifiers and image filenames when integrating the data with other datasets to maintain traceability between field measurements and photographic records. Any modifications, preprocessing steps, or derived datasets should be clearly documented to ensure transparency and reproducibility.

### Software and Hardware Requirements

Software: Spreadsheet or CSV-compatible software to view the tabular files; image-viewing software for the field photographs. R (version 4.3.1) may be used to reproduce analyses, if applicable.
Hardware: No specialized hardware is required to access the dataset.


---

## PROPOSED CITATION

Fiala, J. (2026). Dataset of Spring Wheat Growth, Physiology, and Yield under Drought Stress and Different Irrigation Regimes  (Version 1.0) [Data set]. Zenodo. https://doi.org/00000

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


