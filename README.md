# README_FILES_EXAMPLES
This README template containing examples is authored by the **Collective of Data Stewards of the Czech Data Stewards Community** and is licensed under a [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). The full list of authors can be found [here](https://github.com/Czech-Data-Steward-Community/README_FILES/blob/main/Collective_datastewards.md).  

The readme files here are meant to be used for data documentation, not software. Software has other needs to be documented that might be missing from these readme templates.

## LICENSE:

This project is dual-licensed to accommodate both documentation text and structural data/code files.

### Documentation License (Markdown & Text)
All human-readable narrative text, template prose, and examples contained within `.md` and `.txt` files are licensed under the **Creative Commons Attribution 4.0 International License (CC BY 4.0)**. 
To view a copy of this license, visit: https://creativecommons.org/licenses/by/4.0/

### Software & Structure License (JSON & Workflows)
All machine-readable data structures, configuration files (including `.json` templates), and GitHub Actions automation workflows are licensed under the **Apache License 2.0**.

---
This template was based on the [README Template Suite](https://doi.org/10.5281/zenodo.20624364) for Archaeology created by Tobiáš Kolmačka (ORCID: [0009-0006-7760-7320](https://orcid.org/0009-0006-7760-7320)) and developed to support researchers at the Institute of Archaeology of the Czech Academy of Sciences, Prague (IAP-CAS = ARÚ).

In the acknowledgement section you will find the attribution of the authors of this template already implemented. Feel free to change it accordingly, and do not forget to mention changes you did.

---
## How does it work?

The files for the end users are located in the `templates/` folder and named based on their format: [README-TXT](./templates/README-TXT.txt), [README-MD](./templates/README-MD.md) and [README-JSON](./templates/README-JSON.json). You can copy/download and use the format that suits you the most.

The core-file.md is the file where all changes are made when an update is needed. The files named "guide-format" are used in combination with the core file to automatically do the updates on the separate readme files for the end users, without the need to manually change all three files. In workflows you can see the files generated with AI (Gemini), which are used for this combination of the files. All templates have the same content, so you only need to choose the format you prefer. 

The files "guide-format.format" contain instructions on how to fill in the README template based on the format style. Inside the readme there are explicit instructions for each section. You can remove any part that is unecessary for you. After you fill in the sections you can delete the instructions and keep only what is useful for your actual project or data file.

---

## JSON validation and Zenodo metadata

The JSON template is validated by [schema.json](./schema.json), which uses JSON Schema Draft 2020-12. It supports both the reusable template and completed README-JSON files:

- Template mode keeps the instructional `guidelines` array and permits empty values.
- Completed mode removes `guidelines` and requires authors, contact, dataset license, README version, PID, and brief description.
- Optional sections may be removed, and custom metadata properties are allowed.

See the [README-JSON validation guide](https://github.com/Czech-Data-Steward-Community/README_FILES_EXAMPLES/blob/main/JSON-Zenodo-example/README-JSON%20validation.md) for required and optional fields, minimal valid files, layered validation, and Docker commands for Windows, Linux, macOS, and WSL.

The [README-JSON to Zenodo conversion guide](https://github.com/Czech-Data-Steward-Community/README_FILES_EXAMPLES/blob/main/JSON-Zenodo-example/README-JSON%20to%20Zenodo%20json%20conversion.md) explains how to map README content to Zenodo metadata, create `.zenodo.json` or an API request body, validate the result locally, and test it safely in the Zenodo sandbox before publication.

Recommended workflow:

1. Complete and validate the README-JSON file.
2. Convert the relevant fields to Zenodo metadata and manually add title, upload type, publication date, and access rights.
3. Validate the Zenodo JSON with the published Zenodo schema.
4. Create an unpublished sandbox draft and review the server response before publishing.

---
## Generate All Formats Locally
If you prefer to work locally on your own computer—or want to fill out only one template (either .md or .txt) and generate the remaining formats automatically—you can use the converter script provided in this repository.

Download or copy the [converter](templates/converter_2json.py) and use the [instructions](https://github.com/Czech-Data-Steward-Community/README_FILES_EXAMPLES/blob/main/templates/How%20to%20convert%20MD%20or%20TXT%20to%20JSON.md) to convert one of your text formats (either .md or .txt) to json, as well as the second text format. The converter was made by code created by Gemini and prompted by G. Koutentaki.

---

<img width="3052" height="648" alt="nrp" src="https://github.com/user-attachments/assets/dee4d9d3-97fe-44a7-aa63-07db31611e2e" />

**This project output was developed with financial contributions from the EOSC CZ initiative throught the project National Repository Platform for Research Data (CZ.02.01.01/00/23_014/0008787) funded by Programme Johannes Amos Comenius (P JAC) of the Ministry of Education, Youth and Sports of the Czech Republic (MEYS).** 

<img width="3840" height="501" alt="msmt" src="https://github.com/user-attachments/assets/e265384a-5c08-41f3-9e09-af72d5c6ae6d" />

**
