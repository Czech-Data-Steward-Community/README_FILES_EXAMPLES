

# YOUR TEMPLATE STARTS HERE 

Specific discipline examples of this file: Chemistry

# DATASET NAME: Raman spectra of rat thymus tissue

## BASIC INFORMATION

Author(s):  
Daniela, Janstova, 0000-0002-0300-3878
Main contact: janstovd@vscht.cz  
Dataset license: [CC-BY 4.0]  
README version: 1.1
DOI: 10.5281/zenodo.18989675

Creators:
- Matyas Garnol (0009-0006-8397-1364), Dept. of Analytical Chemistry. Faculty of Chemical Engineering, University of chemistry and Technology, Prague (Investigation, Methodology)

- Daniela Janstova (0000-0002-0300-3878), Dept. of Mathematics, Cybernetics and Informatics, Faculty of Chemical Engineering, University of chemistry and Technology, Prague (Conceptualization, Formal analysis, Funding acquisition, Investigation, Methodology, Project Administration, Software, Visualization)

- Jan Valis (0000-0003-0349-6868), Dept. of Analytical Chemistry. Faculty of Chemical Engineering, University of chemistry and Technology, Prague (Conceptualization, Data curation, Investigation, Methodology)

- Marcela Dendisova (0000-0002-5895-243X), Dept. of Physical Chemistry. Faculty of Chemical Engineering, University of chemistry and Technology, Prague (Resources - HW, Supervision)

- Jan Mares (0000-0003-4693-2519), Dept. of Mathematics, Cybernetics and Informatics, Faculty of Chemical Engineering, University of chemistry and Technology, Prague (Resources - HW&SW, Supervision)

Contributors:
- Veronika Spisska (0000-0003-2339-4906), Dept. of Physiology, Faculty of Science, Charles University (Resources - samples)

---

## DESCRIPTION

### Brief Description

This labeled dataset can be used to train and evaluate pre-processing methods as well as machine-learning methods for classification of Raman spectra of biological samples.

### Research Context

Raman spectroscopy offers a powerful, label-free approach for molecular characterization of biological tissues, with enormous potential for advancing tissue diagnostics. Here, we present a controlled dataset of rat thymus Raman spectra measured under near-native conditions (non-fixed, unstained cryosections). Both normal healthy and cancerous tissue samples were measured. 

### Related Publications

Daniela Janstová, Matyáš Garnol, Veronika Spišská, Jakub Tomeš, Hana Josífková, Vasilisa Kostromina, Jan Vališ, Marcela Dendisová, Jan Mareš. Raman spectroscopy of near-native rat thymic tissue: A proof-of-concept study with automated quality control and day-level validation, Microchemical Journal, Volume 231, 2026, 119998,
ISSN 0026-265X, https://doi.org/10.1016/j.microc.2026.119998 

---

## DATASET/COLLECTION CONTENTS

### Directory Structure

```
│── 000_ReadMe.md
│── 000_Documentation
│── 001_Data-Raw
│── 002_Data-Processed
│── 003_Data-Analyzed
├── 004_Code
├── 005_Publications
```

### File Descriptions
  
-Raman spectra
   -  converted format: .TXT
   -   horizontal axis/first column: Raman shift (cm^-1)
   -  vertical axis/second column: Intensity (a.u.)
   -  delimiter: tabulator

### Naming Conventions 

#### 001_Data-Raw

- Rat_Sample_Diagnosis_CutThickness_YYYYMMDD_[description]
     - Rat ('Rat' and 3 character number)
     - Sample (Thymus)
     - Diagnosis (Normal or Tumour)
     - Cut thickness (um)
     - Date of measurement = YYYYMMDD

- Description for Raman spectra: [NoOfAccumulations_AccumulationTime_Power_MapNoXNo_MapIteration_X_coordinates_Y_coordinates_TimeOfMeasurement]
        - No. of accumulations (for averaging)
        - Accumulation time (s)
        - Laser power (% out of 1000 mW on output/30 mW on sample)
        - Map dimension
        - Map Iteration
        - X coordinates
        - Y coordinates
        - TimeOfMeasurement (0 on start)

* e.g.: Rat001_Thymus_Normal_60um_20250810_40a_5s_50pct_map_20x15_43_X_831.457_Y_19.549_Time_1311
     - Rat = 001
     - Sample = thymus
     - Cut thickness = 60um = 60 μm
     - Diagnosis = normal
     - Date = YYYYMMDD = 20250810
     - No. of accumulations (for averaging) = 40a = 40 x
     - Accumulation time = 5s
     - Laser power = 50pct = 50 % of maximal power (1000 mW at source, 30 mW on sample)
     - Map dimension = 20x15
     - Map Iteration = 43
     - X coordinates = X_831.457
     - Y coordinates = Y_19.549
     - TimeOfMeasurement = 1311 s from the start

---

## METHODOLOGY-PROVENANCE

### Collection/Creation of Data

Thymus tissues were obtained from three Wistar rats (Rattus norvegicus domestica, Velaz Ltd., Prague, Czech Republic) as part of the experimental work conducted at the Faculty of Science, Charles University (Prague, Czech Republic). 

Animal euthanasia was followed by rapid dissection and isolation of the thymus. Immediately after excision, tissues were snap-frozen on dry ice (−78 °C) to prevent enzymatic degradation and preserve native biochemical composition. After complete freezing, samples were transferred into sterile microcentrifuge tubes and stored at −80 °C until further processing. 

Frozen thymus tissues were embedded in Tissue-Tek OCT Cryomount compound (Sakura Finetek, Japan) and mounted onto a metal specimen holder. Cryosectioning was performed using a Leica CM1950 cryostat (Leica Microsystems, Germany) at approximately −20 °C. 60 μm thick sections provided the highest signal-to-noise ration without compromising section integrity. Prepared cryosections were immediately stored at −80 °C until Raman measurements. Prior to spectral acquisition, sections were allowed to equilibrate to room temperature under ambient laboratory conditions.


- Method of collection/production:

Raman spectra of thymus tissue were acquired using an inVia Raman microscope (Renishaw, UK) equipped with a 785 nm diode laser (max output 1000 mW on output/30 mW on sample with 100× objective), and a thermo-electrically cooled CCD detector. The spectral resolution was approximately 2 cm−1. Acquisition parameters were: 15 mW power on sample, 5 s exposure and 40 accumulations (total integration time 200 s). Prior to spectral acquisition, the spectrometer was calibrated using the characteristic silicon Raman band at 520.7 cm−1 to ensure spectral accuracy. Spectra were collected from multiple spatially distributed positions across each tissue section according to a predefined acquisition strategy to minimize spatial sampling bias. All measurements were performed under ex vivo near-native conditions without chemical fixation, staining, dehydration, or additional chemical treatment, thereby minimizing potential alterations of the intrinsic biochemical composition.

---

## DATA PROCESSING

### Processing

The dataset contains only raw data; therefore, no processing is described.

---

## REUSE

### License and Terms of Use

- ReadMe by Jan Valis is licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)
- Dataset Raman spectra of rat thymus tissue by Matyas Garnol, Daniela Janstova, Jan Valis, Marcela Dendisova and Jan Mares is licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/) 

---

## ETHICS AND DATA PROTECTION

### Ethical Approval

All experimental procedures were conducted in strict accordance with the Guide for the Care and Use of Laboratory Animals of the National Institutes of Health and complied with the Animal Protection Law of the Czech Republic. The experimental protocol was approved by the Ministry of Education, Youth and Sports of the Czech Republic (approval number: MSMT-31592/2019-4, December 2, 2019).

---

## ACKNOWLEDGEMENTS

This README was based on the template/examples authored by the **[Collective of Data Stewards of the Czech Data Stewards Community](https://github.com/Czech-Data-Steward-Community/README_FILES/blob/main/Collective_datastewards.md)** and is licensed under a [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

---

## README FILE CHANGE HISTORY

README_v 1.0 (20260603) `Initial publication of the readme file.` 

README_v 1.1 (20260603) `Updates made with respect to increased no. of spectra.`  

README_v 1.2 (20261204) `The original readme file was reworked for educational purposes and published in the collection of readme files examples https://github.com/Czech-Data-Steward-Community.`





