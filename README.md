# From Professional Photography Workflow to AI Training Data (v3.0)

**Author:** [Dejan Nikolić](https://photo-fotograf.com/) | Foto D&D Kruševac  
**ORCID:** [![ORCID](https://img.shields.io/badge/ORCID-0009--0001--8586--6158-green)](https://orcid.org/0009-0001-8586-6158)  
**Paper & Methodology (Zenodo v3.0):** [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25302855.svg)](https://doi.org/10.5281/zenodo.25302855)  
**All Versions (Concept DOI):** [![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.24161364-blue)](https://doi.org/10.5281/zenodo.24161364)  
**Dataset (Kaggle):** [Structured AI Image Annotation Framework](https://www.kaggle.com/datasets/fotofotograf/structured-ai-image-annotation-framework)

## Overview
This repository contains the pilot data and generation scripts for a reproducible image annotation framework designed to translate professional commercial photography workflows into structured, machine-readable training and evaluation data for Vision-Language Models (VLMs).

Standard AI datasets often rely on generic, web-scraped captions that lack technical depth. To bridge this semantic gap, the framework integrates **five core components**: a **four-layer annotation schema**, an acquisition-metadata block for illumination spectrum, a binary quality-control (QC) protocol, a GDPR/EU AI Act-aligned licensing and privacy model, and a protocol for measuring skin and face colour fidelity:

1. **Factual description:** Objectively visible elements, without interpretation.
2. **Technical analysis:** Exposure, focal length, depth of field, colour rendition, and optical artifacts.
3. **Contextual purpose:** Intended use case and stylistic goal.
4. **Usage decision:** Binary pass/fail metrics and required RAW/colour corrections.

### Illumination Metadata & Skin Fidelity (v3.0)
A key feature of this framework is treating illumination quality and facial colour fidelity as explicit, machine-readable variables (covering testable hypotheses **H1 to H4**):
* **Spectral Quality Metrics:** Records correlated colour temperature (`CCT`), `Duv`, `CRI/Ra`, `R9`, `TM-30` (`Rf`, `Rg`), `TLCI`, and the Academy Spectral Similarity Index (`SSI`) to document residual hue shifts after white balance.
* **Variable & Mixed-Lighting Dynamics:** Introduces `lighting_consistency` tags (`single_source`, `mixed_spatial`, `variable_sequence`) based on $\Delta u'v'$ chromaticity thresholds to track lighting-induced chromatic and identity drift across frames and facial geometry.
* **Skin and Face Fidelity Protocol:** Incorporates objective `CIELAB` colorimetry, 10-point **Monk Skin Tone (MST)** ratings, chart-based $\Delta E_{00}$ error reporting per MST bin, and retouching provenance.

## Repository Contents
- `pilot_annotations.jsonl` — The structured annotations for the pilot dataset (schema v3.0).
- `generate_annotations.py` — Python script used to compile the JSONL file and calculate SHA-256 hashes for data integrity.

## License
This project and dataset are licensed under the **Creative Commons Attribution 4.0 International (CC BY 4.0)**. You are free to share and adapt the material for any purpose, even commercially, as long as appropriate credit is given to the author.
