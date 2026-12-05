<div align="center">

<h1>GAMDFormer: A Gated Attention Modulation Transformer with Dual-Domain Interaction for Image Restoration</h1>

<p>
  <strong>Debashis Das</strong> and <strong>Suman Kumar Maji</strong>
</p>

<p>
  <em>Accepted in <strong>IEEE Transactions on Consumer Electronics (IEEE TCE)</strong></em>
</p>

<p>
  <img src="https://img.shields.io/badge/IEEE%20TCE-Accepted-00629B?style=for-the-badge" alt="Accepted in IEEE Transactions on Consumer Electronics"/>
  <a href="https://github.com/debashis15/GAMDFormer/releases/tag/v1.0"><img src="https://img.shields.io/badge/Visuals_Release-v1.0-2ea44f?style=for-the-badge" alt="Visuals Release v1.0"/></a>
  <img src="https://img.shields.io/badge/Tasks-Denoising%20%7C%20LLIE%20%7C%20Deblurring-6f42c1?style=for-the-badge" alt="Tasks"/>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-lightgrey?style=for-the-badge" alt="MIT License"/></a>
</p>

<p>
  <a href="#abstract">Abstract</a> •
  <a href="#released-visual-results">Released Visuals</a> •
  <a href="#visual-comparisons">Visual Comparisons</a> •
  <a href="#quantitative-results">Quantitative Results</a> •
  <a href="#metric-verification">Verification</a> •
  <a href="#citation">Citation</a>
</p>

</div>

---

## Abstract

Restoring a clean image from a degraded observation is fundamentally ill-posed: a unified restoration framework must suppress complex sensor noise, recover under-exposed low-light content, and invert severe motion blur across diverse consumer imaging scenarios. **GAMDFormer** addresses these challenges with a hierarchical encoder–decoder transformer that couples gated channel-spatial attention modulation with dual-domain spatial–frequency interaction.

> **Release Policy:** Due to ongoing proprietary deployment, the model implementation and pretrained weights are not publicly distributed in this repository. To support transparent qualitative and quantitative evaluation, all **full test-set generated visual outputs** (`SIDD`, `LOLv1`, `GoPro`) and a standalone **metric verification script** (`evaluate_results.py`) are publicly released.

---

## Released Visual Results

Download the complete restored test-set visual outputs from [**GitHub Releases (`v1.0`)**](https://github.com/debashis15/GAMDFormer/releases/tag/v1.0):

| Benchmark | Task | Test Images | Format | Download (`v1.0`) |
| :--- | :--- | :---: | :---: | :---: |
| **SIDD** | Real Image Denoising | 1,280 | PNG | [SIDD_visuals.zip](https://github.com/debashis15/GAMDFormer/releases/download/v1.0/SIDD_visuals.zip) |
| **LOLv1** | Low-Light Image Enhancement | 15 | PNG | [LOLv1_visuals.zip](https://github.com/debashis15/GAMDFormer/releases/download/v1.0/LOLv1_visuals.zip) |
| **GoPro** | Single-Image Motion Deblurring | 1,111 | PNG | [GoPro_visuals.zip](https://github.com/debashis15/GAMDFormer/releases/download/v1.0/GoPro_visuals.zip) |

---

## Visual Comparisons

### 1. Real Image Denoising (SIDD)
<div align="center">
  <img src="assets/vis_sidd.png" width="88%" alt="SIDD Real Denoising Visual Results"/>
  <br/>
  <sub>Representative results on SIDD: Degraded Input (left), GAMDFormer (middle), Ground Truth (right).</sub>
</div>

### 2. Low-Light Image Enhancement (LOLv1)
<div align="center">
  <img src="assets/vis_lolv1.png" width="88%" alt="LOLv1 Low-Light Enhancement Visual Results"/>
  <br/>
  <sub>Representative results on LOLv1: Degraded Input (left), GAMDFormer (middle), Ground Truth (right).</sub>
</div>

### 3. Single-Image Motion Deblurring (GoPro)
<div align="center">
  <img src="assets/vis_gopro.png" width="88%" alt="GoPro Motion Deblurring Visual Results"/>
  <br/>
  <sub>Representative results on GoPro: Degraded Input (left), GAMDFormer (middle), Ground Truth (right).</sub>
</div>

---

## Quantitative Results

### 1. Image Denoising (Synthetic Blind Gaussian Color, `σ ∈ [0, 55]`)
| Benchmark | Noise Level (`σ`) | PSNR (dB) ↑ | SSIM ↑ |
| :--- | :---: | :---: | :---: |
| **CBSD68** | 15 | **34.2542** | **0.9343** |
| **CBSD68** | 25 | **31.6278** | **0.8924** |
| **CBSD68** | 50 | **28.4270** | **0.8105** |

### 2. Low-Light Image Enhancement (Paired & Unpaired Benchmarks)

**Paired Benchmarks:**
| Benchmark | Test Images | PSNR (dB) ↑ | SSIM ↑ |
| :--- | :---: | :---: | :---: |
| **LOLv1** | 15 | **20.8925** | **0.7856** |
| **LOLv2-Real** | 100 | **21.9646** | **0.8148** |
| **MIT-Adobe FiveK** | 500 | **24.2760** | **0.8977** |

**Unpaired Real-World Benchmarks (No-Reference NIQE ↓):**
| Benchmark | DICM | LIME | MEF | NPE | Average |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **NIQE ↓** | **3.9604** | **4.8739** | **3.7836** | **4.0349** | **4.1632** |

### 3. Single-Image Motion Deblurring
| Benchmark | Test Images | PSNR (dB) ↑ | SSIM ↑ |
| :--- | :---: | :---: | :---: |
| **GoPro** | 1,111 | **30.0383** | **0.8980** |
| **HIDE** | — | — | — |
| **RealBlur-J** | — | — | — |
| **RealBlur-R** | — | — | — |

---

## Metric Verification

PSNR and SSIM (11×11 Gaussian window, `σ = 1.5`) can be verified directly on the released visual outputs against standard ground-truth benchmarks:

```bash
git clone https://github.com/debashis15/GAMDFormer.git
cd GAMDFormer
pip install -r requirements.txt

python evaluate_results.py \
  --pred_dir path/to/extracted_visuals \
  --gt_dir path/to/ground_truth \
  --report_dir reports/benchmark_name
```

---

## Repository Structure

```text
GAMDFormer/
├── assets/                  # Representative qualitative comparisons (SIDD, LOLv1, GoPro)
├── evaluate_results.py      # Standalone PSNR and SSIM evaluation script
├── requirements.txt         # Evaluation dependencies
├── LICENSE                  # MIT License
└── README.md
```

---

## Citation

If you find **GAMDFormer** useful in your research, please cite our IEEE TCE paper:

```bibtex
@article{das2026gamdformer,
  title   = {GAMDFormer: A Gated Attention Modulation Transformer with Dual-Domain Interaction for Image Restoration},
  author  = {Das, Debashis and Maji, Suman Kumar},
  journal = {IEEE Transactions on Consumer Electronics},
  year    = {2026}
}
```

## License

This repository is released under the [MIT License](LICENSE).
