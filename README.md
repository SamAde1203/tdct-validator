# TDCT – Trial Design Consistency Testing  
[![DOI](https://zenodo.org/badge/1111392599.svg)](https://doi.org/10.5281/zenodo.17844210)

Automated, reproducible protocol validation for detecting methodological, logical, and safety-related flaws in clinical trial protocols **before** participant enrolment.

TDCT was developed as part of the research paper:

**Adeyemi S. (2025)**  
*Automated Trial Design Consistency Testing (TDCT): A Validation System for Identifying Protocol Design Flaws Before Clinical Trial Initiation.*

---

## 📌 Overview

TDCT (Trial Design Consistency Testing) is a modular, validator-driven framework that performs **unit-test–style checks** on clinical trial protocols.  
It converts protocol content into structured YAML and automatically evaluates:

- Safety logic  
- Eligibility rules  
- Endpoint consistency  
- Intervention design  
- Measurement standardisation  
- Regulatory/operational risks  

This makes protocol review **systematic, reproducible, and computational** instead of manual-only.

---

## ⭐ Key Features

### ✔ Automated Protocol Scanning
Converts raw protocol text into structured YAML and runs 20 validators.

### ✔ Detects Critical Design Flaws
Identifies:
- safety gaps  
- endpoint contradictions  
- dosing errors  
- missing exclusions  
- measurement inconsistencies  
- improper classifications  

### ✔ Validated on Real Clinical Trials
TDCT was tested on:

| Trial | Phase | N | Findings |
|-------|-------|------|----------|
| **HUNTER** | Ib/IIa | 60 | 7 findings |
| **ACCORD** | III | 10,251 | 5 findings |
| **SPRINT** | III | 9,361 | 7 findings |

### ✔ Research Impact
Retrospective validation shows TDCT could have *prevented or flagged*:

- Early ACCORD termination (USD 45M impact)  
- SPRINT BP measurement controversy  
- Safety risks in the first-in-human HUNTER trial  

---

## 📁 Repository Structure

```text
tdct-validator/
├── tdct/            # runner, utilities, validators, schema
├── protocols/       # HUNTER, ACCORD and SPRINT protocol YAML files
├── findings/        # findings JSON files
├── examples/        # example input and the output TDCT produces from it
├── tests/           # automated tests
├── CITATION.cff
├── requirements.txt
├── LICENSE
└── README.md
```

---

## ⚙ Installation

```bash
git clone https://github.com/SamAde1203/tdct-validator.git
cd tdct-validator
pip install -r requirements.txt
```

## ▶ Running TDCT

```bash
python -m tdct --protocol protocols/hunter_protocol.yaml --out hunter_results.json
```

Without `--out`, results are saved to `findings/<trial_id>_findings.json`.
Each validator runs only when it applies to the protocol. Any validator that
fails is listed under `errors` in the output.

## 🧩 Protocol format

Use the files in `protocols/` or `examples/example_input.yaml` as your template.
The nested layout in `tdct/schema/protocol_schema.yaml` is not yet read by the
validators.

## ✅ Tests

```bash
pip install pytest
python -m pytest
```

## 📜 License

TDCT is released under the MIT License.

## 📖 Citation

If you use TDCT in your research, please cite:

> Adeyemi, S. (2025). TDCT – Trial Design Consistency Testing (Version 1.0.0) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.17844210

## 🧾 Software Availability Statement (for your paper)
TDCT v1.0.0 is openly available under the MIT License at:

GitHub: https://github.com/SamAde1203/tdct-validator

Zenodo archive (DOI): https://doi.org/10.5281/zenodo.17844210

All protocol schemas, validators, and replication files for HUNTER, ACCORD, and SPRINT are included in the release.

## 🤝 Contributing
We welcome contributions including:

- New validators
- Auto-extraction NLP modules
- Protocol schemas
- TA-specific validator packs (oncology, CNS, paediatrics)

Submit a pull request or open an issue.

## 🙏 Acknowledgments
TDCT was created independently by Sam Adeyemi, MSc (UK).
No institutional funding was used.

Public protocol sources: ClinicalTrials.gov
