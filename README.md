# Multimodal Neuro-Vascular Symbiotic Transformer (NVST-Ultra & Omni)

<!-- STANDARDS_BADGES_START -->
[![CI](https://github.com/Runtime-Slayers/carotid-ultrasound-deep-fusion/actions/workflows/ci.yml/badge.svg)](https://github.com/Runtime-Slayers/carotid-ultrasound-deep-fusion/actions/workflows/ci.yml)
[![CodeQL](https://github.com/Runtime-Slayers/carotid-ultrasound-deep-fusion/actions/workflows/codeql.yml/badge.svg)](https://github.com/Runtime-Slayers/carotid-ultrasound-deep-fusion/actions/workflows/codeql.yml)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/Runtime-Slayers/carotid-ultrasound-deep-fusion/badge)](https://scorecard.dev/viewer/?uri=github.com/Runtime-Slayers/carotid-ultrasound-deep-fusion)
[![fair-software.eu (3/5)](https://img.shields.io/badge/fair--software.eu-%E2%97%8F%20%20%E2%97%8F%20%20%E2%97%8B%20%20%E2%97%8F%20%20%E2%97%8B-yellow)](https://fair-software.eu)
[![REUSE status](https://api.reuse.software/badge/github.com/Runtime-Slayers/carotid-ultrasound-deep-fusion)](https://api.reuse.software/info/github.com/Runtime-Slayers/carotid-ultrasound-deep-fusion)
[![codecov](https://codecov.io/gh/Runtime-Slayers/carotid-ultrasound-deep-fusion/graph/badge.svg)](https://codecov.io/gh/Runtime-Slayers/carotid-ultrasound-deep-fusion)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Runtime-Slayers/carotid-ultrasound-deep-fusion/blob/main/NVST_Omni_Radiomics_Fusion.ipynb)
[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/Runtime-Slayers/carotid-ultrasound-deep-fusion/HEAD)
<!-- ZENODO_DOI_BADGE -->
<!-- SWHID_BADGE -->
<!-- RRID_BADGE -->
<!-- BIOTOOLS_BADGE -->
<!-- OSF_BADGE -->
<!-- OPENSSF_BEST_PRACTICES_BADGE -->
<!-- READTHEDOCS_BADGE -->
<!-- PREPRINT_OR_JOSS_BADGE -->
<!-- STANDARDS_BADGES_END -->

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Track: Architecture-Defining Core](https://img.shields.io/badge/Track-Architecture--Defining%20Core-103A66.svg)](docs/)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

> **Project Architecture vs. Domain Mapping**: This repository serves as the **Architecture-Defining Core** of the NVST framework (`NVSTUltra`, `TabularGatedNetwork`, `SymmetryGate`, `CrossModalDecoder`, `OmniFusionNet`), paired with its Carotid Ultrasound Boundary Study (CUBS) data adapter. For unsupervised clinical allostasis profiling in the vascular pathology domain, see [vascular-allostatic-load-analysis](https://github.com/Runtime-Slayers/vascular-allostatic-load-analysis).

---

## Architecture Overview

```mermaid
graph TD
    A[Bilateral Carotid B-Mode Ultrasound L & R] --> B[VascularAugmentation: CLAHE + Normalize]
    B --> C[SwinV2-Tiny Backbone: 256x256 -> 768-D]
    C --> D[SymmetryGate: Contralateral Fusion]
    E[Clinical Biomarkers: CUBS] --> F[TabularGatedNetwork: 3-Layer GLU + LayerNorm]
    D --> G[CrossModalDecoder: 3x8-Head Co-Attention]
    F --> G
    G --> H[Multimodal Representation + Reconstruction Head]
```

### Models Included
1. **`NVST_Ultra_Deep_Fusion.ipynb` (`NVSTUltra`)**: Dual-view Siamese Swin Transformer V2 (`swinv2_tiny_window8_256`), contralateral `SymmetryGate`, 3-layer GLU `TabularGatedNetwork`, 3-block recursive `CrossModalDecoder`, and auxiliary clinical biomarker reconstruction head.
2. **`NVST_Omni_Radiomics_Fusion.ipynb` (`OmniFusionNet` + `AllostasisProfiler`)**: Tri-stream hybrid fusion combining SwinV2 embeddings, bilateral OpenCV radiomics (`RadiomicsEngine`), and clinical features, followed by **PCA-regularized** (`n_components <= 32`) normotensive-calibrated Mahalanobis scoring.

---

## Key Code Rectifications Applied
- **Eliminated Random Fallback Labels**: Removed `np.random.randint(0, 5)` and replaced it with real CUBS binary `Hypertension` classification (or deterministic baseline cardio-metabolic stratification).
- **Eliminated Target & Split Leakage**: Dropped duplicate `Sex.1` / `Unnamed` CSV columns, excluded clinical outcome columns (`Hypertension`, `Base CVE`, `FUPEvents`, `TimetoEvent`) from predictors, and fit `QuantileTransformer` + median imputation strictly on the training fold.
- **Fixed `AllostasisProfiler` $N < p=2304$ Singularity**: Added `StandardScaler` + `PCA` dimensionality reduction fit strictly on normotensive controls (`y == 0`), fixing the silent `MinCovDet` failure that previously returned constant `5.0`.
- **Fixed Dataset & Runtime Bugs**: Added `LayerNorm` batch-size invariance, Albumentations v1/v2 `CoarseDropout` compatibility, bilateral `_L`/`_R` radiomics averaging, `UnboundLocalError` guard, and cross-platform path resolution + `DEMO_MODE`.

---

## Stage-by-Stage Technical Documentation (`docs/`)

| Stage | PDF Document | Scope |
|---|---|---|
| **Stage 01** | [Stage_01_CUBS_Data_Ingestion_and_Leakage_Free_Preprocessing.pdf](docs/Stage_01_CUBS_Data_Ingestion_and_Leakage_Free_Preprocessing.pdf) | CUBS `;`/`,` CSV parsing, duplicate `Sex.1` removal, leakage-free train/val split, CLAHE |
| **Stage 02** | [Stage_02_NVST_Ultra_Dual_SwinV2_and_Symmetry_Gate.pdf](docs/Stage_02_NVST_Ultra_Dual_SwinV2_and_Symmetry_Gate.pdf) | Weight-shared `swinv2_tiny_window8_256` & contralateral `SymmetryGate` |
| **Stage 03** | [Stage_03_Tabular_GLU_and_CrossModal_CoAttention_Decoder.pdf](docs/Stage_03_Tabular_GLU_and_CrossModal_CoAttention_Decoder.pdf) | 3-Layer GLU, recursive co-attention, Mixup, clinical reconstruction head |
| **Stage 04** | [Stage_04_NVST_Omni_TriStream_Radiomics_Fusion_and_Latent_Allostasis.pdf](docs/Stage_04_NVST_Omni_TriStream_Radiomics_Fusion_and_Latent_Allostasis.pdf) | Bilateral radiomics, 2304-D tri-stream fusion, PCA + FastMCD latent profiling |

---

## Installation & Execution

```bash
pip install -r requirements.txt
```

Set `NVST_CSV_PATH` and `NVST_IMG_DIR` (or place the CUBS dataset under `./DATASET_CUBS/`). If no dataset is mounted, notebooks automatically execute an end-to-end synthetic `DEMO_MODE` verification run.

---

## Citation & License
Dataset citation: Meiburger, K. M. et al., *"Carotid Ultrasound Boundary Study (CUBS): an open multi-center analysis of computerized intima-media thickness measurement systems and their clinical impact"*, *Ultrasound in Medicine and Biology*, 2021, DOI: `10.1016/j.ultrasmedbio.2021.03.022`.  
Licensed under the **MIT License** — see [LICENSE](LICENSE) and [SECURITY.md](SECURITY.md).
