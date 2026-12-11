#!/usr/bin/env python3
"""
Local offline converter for the Czech Data Steward Community README template.
Converts a filled-in _README-MD.md (or core-file.md) into the exact repository
JSON structure and clean plain-text (_README-TXT.txt) format locally.

Usage:
    python convert_readme.py _README-MD.md
"""

import copy
import json
import re
import sys
from pathlib import Path

JSON_SCHEMA_TEMPLATE = {
    "license": "Apache-2.0 (Structure) / CC-BY-4.0 (Content)",
    "template": {
        "basic_information": {
            "authors": {
                "label": "Author(s)",
                "placeholder": "",
                "value": "",
            },
            "main_contact": {
                "label": "Main contact",
                "placeholder": "email@example.cz",
                "value": "",
            },
            "dataset_license": {
                "label": "Dataset license",
                "placeholder": "CC-BY 4.0",
                "value": "",
            },
            "readme_version": {
                "label": "README version",
                "placeholder": "_README_v1-0",
                "value": "",
            },
            "pid": {
                "label": "PID",
                "placeholder": "https://doi.org/xxxxxxxx",
                "value": "",
            },
            "project_website": {
                "label": "Project website",
                "placeholder": "https://bestproject.cz",
                "value": "",
            },
        },
        "description": {
            "brief_description": {
                "label": "Brief Description",
                "instruction": "Write 2–3 sentences describing what the dataset contains and what it is used for.",
                "value": "",
            },
            "research_context": {
                "label": "Research Context",
                "instruction": "Write a brief description of the research project in which the data were produced. What were the goals? What questions was the research intended to answer?",
                "value": "",
            },
            "related_publications": {
                "label": "Related Publications",
                "instruction": "List of publications (articles and data) where the data were used or presented, or if they are relevant to understanding the dataset.",
                "value": "",
            },
            "directory_structure": {
                "label": "Directory Structure",
                "instruction": "Describe the directory structure. If the structure is complex, you may describe it in text and/or visually using a directory tree, like the one below.",
                "value": "",
            },
            "file_descriptions": {
                "label": "File Descriptions",
                "instruction": "List the data files showing what each file contains. For large datasets, refer to an accompanying file description. If the content is evident from the file name, describe only the directory structure. Don't forget to explain any file names that are not clear.",
                "value": "",
            },
            "naming_conventions": {
                "label": "Naming Conventions",
                "instruction": "Explain any abbreviations used in the file name or inside the data file itself.",
                "value": "",
            },
            "#_abbreviations": {
                "label": "# Abbreviations",
                "instruction": "",
                "value": "",
            },
            "encoding": {
                "label": "Encoding",
                "instruction": "Fill in according to the nature of the data.",
                "value": "",
            },
            "variable_descriptions": {
                "label": "Variable Descriptions",
                "instruction": "List the variables of the data. Include the variable name, data type, unit (if relevant), a brief description, and examples or value ranges where applicable.",
                "value": "",
            },
            "special_values": {
                "label": "Special Values",
                "instruction": "Explain how special values are represented in the data, such as missing data, unknown values, infinity, etc. Specify which concrete values or codes are used for these purposes.",
                "value": "",
            },
            "collection/creation_of_data": {
                "label": "Collection/Creation of Data",
                "instruction": "Describe the method of data collection/creation",
                "value": "",
            },
            "processing": {
                "label": "Processing",
                "instruction": "If the data were produced by transforming other data, describe the original data and the transformation applied. Describe the data processing steps: cleaning, transformation, anonymisation, formatting etc.",
                "value": "",
            },
            "method_of_data_processing": {
                "label": "Method of Data Processing",
                "instruction": "Add the software names (with version) used for the data processing. You can also simply describe the processing workflow, if no software was used.",
                "value": "",
            },
            "data_completeness": {
                "label": "Data Completeness",
                "instruction": "Describe data quality, known limitations, missing values, etc. How was the quality tested? Did you perform an integrity check?",
                "value": "",
            },
            "license_and_terms_of_use": {
                "label": "License and Terms of Use",
                "instruction": "Include the license text or link where it can be found, any copyright notice and any specific conditions for use of the data, for example if individual files are licensed differently.",
                "value": "",
            },
            "restrictions_and_recommendations": {
                "label": "Restrictions and Recommendations",
                "instruction": "State any additional restrictions or recommendations for use.",
                "value": "",
            },
            "software_and_hardware_requirements": {
                "label": "Software and Hardware Requirements",
                "instruction": "Fill in only if the data contain personal data or sensitive information. If the data contain no personal data, delete this section.",
                "value": "",
            },
            "personal_and_sensitive_data_protection": {
                "label": "Personal and Sensitive Data Protection",
                "instruction": "Describe how the protection of personal/sensitive data was ensured, if the data contains sensitive information.",
                "value": "",
            },
            "ethical_approval": {
                "label": "Ethical Approval",
                "instruction": "If ethical approval was required, state:",
                "value": "",
            },
            "informed_consent": {
                "label": "Informed Consent",
                "instruction": "You may thank collaborators, research participants, funding providers, etc.",
                "value": "",
            },
        },
        "metadata": {},
    },
}

# Maps Markdown ### / #### headings to the exact keys in template.description
HEADING_TO_KEY = {
    "brief description": "brief_description",
    "research context": "research_context",
    "related publications": "related_publications",
    "directory structure": "directory_structure",
    "file descriptions": "file_descriptions",
    "naming conventions": "naming_conventions",
    "abbreviations": "#_abbreviations",
    "# abbreviations": "#_abbreviations",
    "encoding": "encoding",
    "variable descriptions": "variable_descriptions",
    "special values": "special_values",
    "collection/creation of data": "collection/creation_of_data",
    "processing": "processing",
    "method of data processing": "method_of_data_processing",
    "data completeness": "data_completeness",
    "license and terms of use": "license_and_terms_of_use",
    "restrictions and recommendations": "restrictions_and_recommendations",
    "software and hardware requirements": "software_and_hardware_requirements",
    "personal and sensitive data protection": "personal_and_sensitive_data_protection",
    "ethical approval": "ethical_approval",
    "informed consent": "informed_consent",
}


def strip_template_boilerplate(text: str) -> str:
    """Keep content starting from '# DATASET NAME:' and remove instruction blockquotes (> ...)."""
    marker = "# DATASET NAME:"
    idx = text.find(marker)
    if idx != -1:
        text = text[idx:]

    lines = [line for line in text.splitlines() if not line.lstrip().startswith(">")]
    return "\n".join(lines).strip()


def clean_brackets(value: str) -> str:
    """Strip surrounding placeholder brackets [ ... ] if present."""
    val = value.strip()
    if val.startswith("[") and val.endswith("]"):
        return val[1:-1].strip()
    return val


def parse_basic_info(section_text: str, basic_info_obj: dict) -> None:
    """Populate values inside template.basic_information."""
    author_match = re.search(
        r"Author\(s\):\s*\n?(.*?)(?=\nMain contact:|\Z)", section_text, re.DOTALL
    )
    if author_match:
        basic_info_obj["authors"]["value"] = clean_brackets(author_match.group(1))

    patterns = {
        "main_contact": r"Main contact:\s*(.+)",
        "dataset_license": r"Dataset license:\s*(.+)",
        "readme_version": r"README version:\s*(.+)",
        "pid": r"PID:\s*(.+)",
        "project_website": r"Project website:\s*(.+)",
    }
    for key, pattern in patterns.items():
        match = re.search(pattern, section_text)
        if match:
            val = match.group(1).strip()
            md_link = re.match(r"\[([^\]]+)\]\([^\)]+\)", val)
            if md_link:
                val = md_link.group(1)
            basic_info_obj[key]["value"] = clean_brackets(val)


def parse_markdown_to_repo_json(md_text: str) -> dict:
    """Populate the exact Czech Data Steward Community JSON structure from Markdown."""
    cleaned = strip_template_boilerplate(md_text)
    output = copy.deepcopy(JSON_SCHEMA_TEMPLATE)
    desc_obj = output["template"]["description"]
    meta_obj = output["template"]["metadata"]

    # 1. Dataset Name -> template.metadata.dataset_name
    title_match = re.search(r"^#\s+DATASET NAME:\s*(.+)$", cleaned, re.MULTILINE)
    if title_match:
        meta_obj["dataset_name"] = clean_brackets(title_match.group(1))

    # 2. Split into ## Top-Level Sections
    h2_blocks = re.split(r"^##\s+", cleaned, flags=re.MULTILINE)[1:]

    for block in h2_blocks:
        header_line, _, body = block.partition("\n")
        section_title = header_line.strip().lower()
        body = re.sub(r"\n---\s*$", "", body.strip()).strip()

        if section_title == "basic information":
            parse_basic_info(body, output["template"]["basic_information"])
            continue

        # Check for ### Subsections (and #### Abbreviations inside Naming Conventions)
        if re.search(r"^###\s+", body, re.MULTILINE):
            h3_blocks = re.split(r"^###\s+", body, flags=re.MULTILINE)[1:]
            for sub in h3_blocks:
                sub_header, _, sub_body = sub.partition("\n")
                sub_title = sub_header.strip().lower()
                sub_body = sub_body.strip()

                # Special handling for Naming Conventions -> #### Abbreviations
                if sub_title == "naming conventions" and re.search(
                    r"^####\s+Abbreviations", sub_body, re.MULTILINE | re.IGNORECASE
                ):
                    nc_part, _, abbr_part = re.split(
                        r"^####\s+Abbreviations\s*\n?",
                        sub_body,
                        maxsplit=1,
                        flags=re.MULTILINE | re.IGNORECASE,
                    )
                    desc_obj["naming_conventions"]["value"] = clean_brackets(nc_part)
                    desc_obj["#_abbreviations"]["value"] = clean_brackets(abbr_part)
                    continue

                target_key = HEADING_TO_KEY.get(sub_title)
                if target_key and target_key in desc_obj:
                    desc_obj[target_key]["value"] = clean_brackets(sub_body)
                else:
                    # Preserve any custom ### subsections added by the researcher
                    custom_key = re.sub(r"[^a-z0-9]+", "_", sub_title).strip("_")
                    meta_obj[custom_key] = clean_brackets(sub_body)
        else:
            # Top-level ## sections without ### (Proposed Citation, Acknowledgements, Change History)
            meta_key = re.sub(r"[^a-z0-9]+", "_", section_title).strip("_")
            meta_obj[meta_key] = clean_brackets(body)

    # Remove deleted/empty optional keys from description if the researcher deleted those sections
    present_headings = {
        h.strip().lower()
        for h in re.findall(r"^###+\s+(.+)$", cleaned, flags=re.MULTILINE)
    }
    for heading_name, json_key in HEADING_TO_KEY.items():
        if heading_name not in present_headings and json_key in desc_obj:
            if not desc_obj[json_key]["value"]:
                del desc_obj[json_key]

    return output


def generate_plain_text(md_text: str) -> str:
    """Convert cleaned Markdown into readable plain text (_README-TXT.txt style)."""
    cleaned = strip_template_boilerplate(md_text)
    txt_lines = []
    for line in cleaned.splitlines():
        line = re.sub(
            r"\[([^\]]+)\]\((mailto:)?([^\)]+)\)",
            lambda m: m.group(1) if m.group(1) == m.group(3) else f"{m.group(1)} ({m.group(3)})",
            line,
        )
        if line.startswith("# "):
            heading = line[2:].strip()
            txt_lines.extend([heading, "=" * len(heading)])
        elif line.startswith("## "):
            heading = line[3:].strip()
            txt_lines.extend(["", heading, "-" * len(heading)])
        elif line.startswith("### "):
            heading = line[4:].strip()
            txt_lines.extend(["", heading.upper()])
        elif line.startswith("#### "):
            heading = line[5:].strip()
            txt_lines.extend(["", heading + ":"])
        elif line.strip() == "---":
            continue
        else:
            txt_lines.append(line.replace("`", ""))

    return "\n".join(txt_lines).strip() + "\n"


def convert_file(input_path: Path) -> None:
    if not input_path.exists():
        print(f"Error: File not found -> {input_path}", file=sys.stderr)
        sys.exit(1)

    raw_md = input_path.read_text(encoding="utf-8")
    structured_data = parse_markdown_to_repo_json(raw_md)
    plain_text = generate_plain_text(raw_md)

    json_out = input_path.with_suffix(".json")
    txt_out = input_path.with_suffix(".txt")

    json_out.write_text(
        json.dumps(structured_data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    txt_out.write_text(plain_text, encoding="utf-8")

    print(f"Generated locally (100% offline):\n  - {json_out}\n  - {txt_out}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python convert_readme.py <path_to_filled_readme.md>")
        sys.exit(1)
    convert_file(Path(sys.argv[1]))
