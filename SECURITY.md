# Security & Clinical Research Policy

## Research-Use-Only Disclaimer
This repository implements computational pathology and multimodal cardiovascular AI research software evaluated on the open Carotid Ultrasound Boundary Study (CUBS) dataset. **It is NOT an FDA/CE-cleared medical device and must NOT be used for autonomous clinical diagnosis or treatment decisions.**

## Credential & Data Privacy Hygiene
- **Zero Hardcoded Secrets**: Never commit API keys, GitHub tokens, or patient-identifiable data.
- **Data Governance**: The CUBS dataset is referenced externally and excluded via `.gitignore`; users must obtain the dataset directly from the original authors (Meiburger et al., 2021).

## Reporting Vulnerabilities
Please report security or scientific integrity issues via GitHub Issues or by contacting the Runtime-Slayers maintainers directly.
