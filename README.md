# Multimodal Neuro-Vascular Symbiotic Transformer (NVST-Ultra & Omni)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![PyTorch 2.0+](https://img.shields.io/badge/pytorch-2.0+-red.svg)](https://pytorch.org/)

This repository implements the core deep learning architecture of the **Neuro-Vascular Symbiotic Transformer (NVST)** framework, designed for joint analysis of carotid ultrasound structural biomarkers and metabolic blood chemistry. The repository includes two primary neural network variants:
1. **NVST-Ultra**: Fuses bilateral carotid ultrasound scans (using Swin Transformer V2 backbones) with clinical metabolic data via a Cross-Modal Co-Attention Decoder.
2. **NVST-Omni**: Integrates a Radiomics feature extraction pipeline with clinical parameters to perform multi-modal fusion and allostatic profile classification.

Designed for clinical explainability and high-accuracy classification, this framework shifts carotid boundary analysis from simple thresholding to a **Deep Phenotyping Engine** for cardiovascular risk estimation.

---

## 📖 Architecture & Methodology

```mermaid
graph TD
    A[Bilateral Ultrasound Scans L & R] --> B[Vascular Contrast Augmentation: CLAHE]
    B --> C[Swin Transformer V2 Backbone]
    C --> D[Symmetry Gate: Asymmetry Analysis]
    
    E[Clinical Blood Markers] --> F[Tabular Gated Network]
    
    D --> G[Cross-Modal Decoder: Co-Attention]
    F --> G
    
    G --> H[Multimodal Latent Vector]
    H --> I[Tri-Level Diagnostics Output]
    I --> I1[Phenotype State: 5 Endotypes]
    I --> I2[Adaptability Index: Allostatic Gap]
    I --> I3[Uncertainty Score: MC Dropout]
```

### 1. NVST-Ultra Framework
* **Bilateral Sequential Pairing**: Specifically matches Left (`{PatientID}_L.tiff`) and Right (`{PatientID}_R.tiff`) ultrasound scans to capture vascular symmetry deviations.
* **Hierarchical Vision Backbone**: Employs `swinv2_tiny_window8_256` or `swinv2_large_window12_192` to process patch windows, extracting fine structural boundaries of vessel walls.
* **Symmetry Gate**: Concatenates bilateral features and calculates mathematical differences to flag unilateral remodeling.
* **Cross-Modal Decoder**: An attention block where scaled clinical vectors (BMI, Glucose, Tchol, HDL, LDL, Trigl, Creat, Apoa1, ApoB) act as the **Query ($Q$)** to the image **Keys ($K$)** and **Values ($V$)**, finding complex physiological cross-correlations.
* **MC Dropout**: Performs Monte Carlo dropout during inference to estimate model confidence and clinical uncertainty.

### 2. NVST-Omni Framework
* **Radiomics Extraction**: Leverages shape and texture filters (vesselness, GLCM texture features, Canney edges) to build a structural profile.
* **Gated Fusion**: Combines clinical tabular profiles with spatial texture vectors through an attention-gated layer.
* **Allostasis Profiling**: Classifies cases into functional health groups and provides an allostatic distance metric.

---

## 📁 Repository Structure

```
.
├── LICENSE
├── README.md
├── requirements.txt
├── NVST_Ultra_Deep_Fusion.ipynb
└── NVST_Omni_Radiomics_Fusion.ipynb
```

---

## 🛠️ Installation & Setup

### Prerequisites
Make sure you have Python 3.8+ installed. You can install all dependencies via:
```bash
pip install -r requirements.txt
```

### Dataset Configuration
To run the notebooks, acquire the **Carotid Ultrasound Boundary Study (CUBS)** dataset and place it in the project root:
```
.
├── DATASET_CUBS/
│   ├── ClinicalDatabase-CUBS.csv
│   └── IMAGES/
│       ├── clin_0001_L.tiff
│       ├── clin_0001_R.tiff
│       └── ...
```

---

## 🚀 Usage

Open the respective Jupyter Notebooks to train and run inference:
- **`NVST_Ultra_Deep_Fusion.ipynb`**: Contains the full PyTorch training loop, bilateral pairing logic, cross-modal attention, and evaluation metrics.
- **`NVST_Omni_Radiomics_Fusion.ipynb`**: Runs the radiomics-based feature extraction and gated fusion profiling pipelines.

---

## 📄 Citation & Attribution
If you use this project or the CUBS database in your research, please cite the following original publication:
```text
Meiburger, Kristen M. et al, "Carotid Ultrasound Boundary Study (CUBS): an open multi-center analysis of computerized intima-media thickness measurement systems and their clinical impact", Ultrasound in Medicine and Biology, 2021, DOI: 10.1016/j.ultrasmedbio.2021.03.022
```

## ⚖️ License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
