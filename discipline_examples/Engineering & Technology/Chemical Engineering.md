YOUR TEMPLATE STARTS HERE 

Specific discipline examples of this file: Chemical and Process Engineering

# DATASET NAME: In-depth CFD simulation of a spray drying process - data

## BASIC INFORMATION

Author(s):  Dominik, Martynek, https://orcid.org/0000-0002-1071-1629 
Main contact: https://orcid.org/0000-0002-1071-1629 
Dataset license: CC-BY 4.0  
README version: _README_v1-1
PID: https://doi.org/10.5281/zenodo.15791349 

This document includes a modified version of the original README file from the published dataset: Martynek, D., Ridvan, L., & Šoóš, M. (2025). In-depth CFD simulation of a spray drying process of Indometacin using Ethanol as a solvent - data [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.15791349. Parts of the file have been changed, reimagined, or removed to create this example. This adapted version is meant for educational purposes. For the official dataset, README and original publication, please refer to the DOI above.

---

## DESCRIPTION

### Brief Description

This record contains data related to the CFD simulation of the spray drying process in the B290 (Büchi) spray dryer, as well as close to the spraying nozzle. The simulation was carried out in Fluent 2023R1 (Ansys) software. The experimental data were prepared on the B290 (Büchi) spray dryer, the particle images were obtained by Clara (Tescan) scanning electron microscope. The metadata about the experimental process are shown in the article In-depth CFD simulation of a spray drying process https://doi.org/10.1016/j.powtec.2026.122217.

### Research Context
This dataset contains the data obtained in the process of writing a publication In-depth CFD simulation of a spray drying process of Indometacin using Ethanol as a solvent. It contains the SEM images of powders, the particle size measurement of those powders, simulated droplet and particle sizes, parametric study outputs and codes used to evaluate the produced data. It also contains the original figures.

### Related Publications

- Publication with methodology: Dominik Martynek, Luděk Ridvan, Miroslav Šoóš,
In-depth CFD simulation of a spray drying process of Indometacin using ethanol as a solvent,
Powder Technology, Volume 473, 2026, 122217, ISSN 0032-5910, https://doi.org/10.1016/j.powtec.2026.122217 

---

## DATASET/COLLECTION CONTENTS

### Directory Structure

The ZIP folder CFD_DM contains several sub-folders, as well as several files that were prepared in the creation of scientific publication: In-depth CFD simulation of a spray drying process. The zip folder Figures contains the named figures used in the preparation of the article in the original quality.

The files in the sub-folder Codes_for_evaluation contain Python codes used for plot generation and evaluation of produced data. 

The sub-folder contains the following files, which contain metadata in their names:

-Droplet_size_analysis - the input files use the column diameter2, which has removed duplicate values
-Particle_size_analysis
-Particle_size_analysis_logscale_line
-Sauter_mean_diameter_analysis
-Single_recirculating_particle_analysis
-Split_factor_analysis
-Steady_state_evaluation


### File Descriptions
  
Sub-folder Final_particle_and_droplet_size_data contains the .xlsx and .csv files, which are the results of the simulation. The data were used for generating figures for the publication, like droplet size histograms or particle size histograms. All diameters described in those files are in unit of meters. 

The sub-folder contains the following files, which contain metadata in their names:

droplet_data_simulation_normal 	- contains spray formation data for the original experiment
outlet_normal_nobreakup 		- contains particle size data from the simulation without considering secondary spray breakup
outlet_normal_breakup		- contains particle size data from the simulation considering secondary spray breakup
outlet_normal_final			- contains particle size data from the simulation considering secondary spray breakup with adjusted breakup parameters
outlet_normal_DRW			- contains particle size data from the simulation considering secondary spray breakup with adjusted breakup parameters and the DRW model turned on
outlet_temperature_final		- contains particle size data from the simulation considering secondary spray breakup with adjusted breakup parameters in the simulation with decreased drying gas inlet temperature
outlet_temperature_DRW		- contains particle size data from the simulation considering secondary spray breakup with adjusted breakup parameters in the simulation with decreased drying gas inlet temperature and the DRW model turned on
droplet_data_simulation_atomization	- contains spray formation data for the experiment with decreased spraying gas flow rate
outlet_lowerflowrate_final		- contains particle size data from the simulation considering secondary spray breakup with adjusted breakup parameters in the simulation with decreased spraying gas flow rate
outlet_lowerflowrate_DRW		- contains particle size data from the simulation considering secondary spray breakup with adjusted breakup parameters in the simulation with decreased spraying gas flow rate and the DRW model turned on

---

## DATA STRUCTURE

The code works with the Python library Pandas, specifically using the read_excel function, and thus needs the files as .xlsx, as recorded. However, for preservation purposes, also the .csv files are enclosed.

### Variable Descriptions

The Wave_model_parametric_study sub-folder contains .xlsx and .csv files that were the outputs of Fluent particle crossing boundary over 10 calculation iterations, 
and correspond to particles leaving the spray dryer. The study was carried out to find best-fitting parameter settings for agreement between the simulation and experimental particle size histograms, and absolute errors between the simulated and experimentally-obtained particle sizes. 

The results were then analyzed using the Particle_size_analysis.py code, and the output fractions1 variable was used as the input to the RMSE.xlsx file in the corresponding column. The columns of the RMSE.xlsx have the same naming as the original data files in this sub-folder, outlet_waveXX_0pY, where the XX is the Wave breakup B1 parameter and ranges between 1 and 60; and Y is part of the B0 Wave breakup parameter, which was set between 20 and 61.

---

## METHODOLOGY-PROVENANCE

### Collection/Creation of Data

- Tools for collection:  

- Discrete Random Walk (DRW) model in Fluent
- Python library Pandas

- Method of collection/production:

The outputs were then evaluated and visualized in the RMSE.xlsx, in the cells A25:I32.

Additional data were generated by utilizing the Discrete Random Walk (DRW) model in Fluent to model the influence of turbulence on the discrete phase, and its results are in the folder DRW. Those data are in the .xlsx and .csv formats, and have the metadata of the simulation run in their name (normal/temperature/atomization).

All diameters described in those files are in units of meters. 

---

## DATA PROCESSING

### Data Completeness

Some parts of the code are commented out, either due to not being used in the final data generation, or due to being part of visualization changes.

---

## REUSE

### License and Terms of Use 

Creative Commons Attribution 4.0 International )(https://creativecommons.org/licenses/by/4.0/).

---

## PROPOSED CITATION

[Dataset]: 
Martynek, D., Ridvan, L., & Šoóš, M. (2025). In-depth CFD simulation of a spray drying process of Indometacin using Ethanol as a solvent - data [Dataset]. In Powder Technology (p. 122217). Zenodo. https://doi.org/10.5281/zenodo.15791349 

---

## ACKNOWLEDGEMENTS

This document includes a modified version of the original README file from the published dataset: Martynek, D., Ridvan, L., & Šoóš, M. (2025). In-depth CFD simulation of a spray drying process of Indometacin using Ethanol as a solvent - data [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.15791349.
This adapted version is used for educational purposes. For the official dataset, README and original publication, please refer to the DOI above.

This README was based on the template authored by the **[Collective of Data Stewards of the Czech Data Stewards Community](https://github.com/Czech-Data-Steward-Community/README_FILES/blob/main/Collective_datastewards.md)** and is licensed under a [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

---

## README FILE CHANGE HISTORY

_README_v1-0 (20250702): Includes the initial publication of the readme.  

_README_v1-1 (20260820): Includes the modified version of this readme, created for educational purposes.
