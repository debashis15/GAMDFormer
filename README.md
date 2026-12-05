<div align="center">

<h1>GAMDFormer</h1>
<h3>A Gated Attention Modulation Transformer with Dual-Domain Interaction for Image Restoration</h3>

<p>
  <a href="https://github.com/debashis15/GAMDFormer/releases/tag/v1.0"><img src="https://img.shields.io/badge/Visuals_Release-v1.0-blue?style=for-the-badge" alt="Visuals Release v1.0"/></a>
  <img src="https://img.shields.io/badge/Tasks-Denoising%20%7C%20LLIE%20%7C%20Deblurring-6f42c1?style=for-the-badge" alt="Tasks"/>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="MIT License"/></a>
</p>

<p>
  <a href="#-overview">Overview</a> •
  <a href="#-released-visual-results">Released Visuals</a> •
  <a href="#-visual-showcase">Visual Showcase</a> •
  <a href="#-quantitative-results">Results</a> •
  <a href="#-metric-verification">Verification</a> •
  <a href="#-citation">Citation</a>
</p>

<p><em>Official project page, quantitative benchmarks, evaluation scripts, and full generated visual outputs for <strong>GAMDFormer</strong> across Real &amp; Synthetic Image Denoising, Low-Light Image Enhancement (LLIE), and Single-Image Motion Deblurring.</em></p>

</div>

---

## ✨ Overview

Restoring a clean image from a degraded observation is fundamentally ill-posed: a unified restoration framework must suppress complex sensor noise, recover under-exposed low-light content, and invert severe motion blur across diverse imaging domains.

**GAMDFormer** introduces a hierarchical encoder–decoder restoration framework coupling gated channel-spatial attention modulation with dual-domain spatial–frequency interaction.

> **Release Policy:** Due to ongoing proprietary deployment of the model architecture, the model implementation and pretrained weights are withheld in this repository. All **full test-set generated visual outputs** (`SIDD`, `LOLv1`, `GoPro`) and standalone **metric verification scripts** are publicly released below for transparent qualitative and quantitative inspection.

---

## 📦 Released Visual Results

Download the full restored test-set images from [**GitHub Releases (`v1.0`)**](https://github.com/debashis15/GAMDFormer/releases/tag/v1.0):

| Benchmark | Restoration Task | Test Images | Format | Download (`v1.0`) |
| :--- | :--- | :---: | :---: | :---: |
| **SIDD** | Real Image Denoising | 1,280 | PNG | [SIDD_visuals.zip](https://github.com/debashis15/GAMDFormer/releases/download/v1.0/SIDD_visuals.zip) |
| **LOLv1** | Low-Light Image Enhancement | 15 | PNG | [LOLv1_visuals.zip](https://github.com/debashis15/GAMDFormer/releases/download/v1.0/LOLv1_visuals.zip) |
| **GoPro** | Single-Image Motion Deblurring | 1,111 | PNG | [GoPro_visuals.zip](https://github.com/debashis15/GAMDFormer/releases/download/v1.0/GoPro_visuals.zip) |

---

## 🖼️ Visual Showcase

### 1. Real Image Denoising — SIDD
<div align="center">
  <img src="assets/vis_sidd.png" width="88%" alt="SIDD Real Denoising Visual Results"/>
  <br/>
  <sub>Qualitative comparison on SIDD real-world noisy images: Degraded Input (left), GAMDFormer (middle), Ground Truth (right).</sub>
</div>

### 2. Low-Light Image Enhancement — LOLv1
<div align="center">
  <img src="assets/vis_lolv1.png" width="88%" alt="LOLv1 Low-Light Enhancement Visual Results"/>
  <br/>
  <sub>Qualitative comparison on LOLv1 low-light images: Degraded Input (left), GAMDFormer (middle), Ground Truth (right).</sub>
</div>

### 3. Single-Image Motion Deblurring — GoPro
<div align="center">
  <img src="assets/vis_gopro.png" width="88%" alt="GoPro Motion Deblurring Visual Results"/>
  <br/>
  <sub>Qualitative comparison on GoPro motion-blurred scenes: Degraded Input (left), GAMDFormer (middle), Ground Truth (right).</sub>
</div>

---

## 📊 Quantitative Results

### Synthetic Blind Gaussian Color Denoising (CBSD68, `σ ∈ [0, 55]`)
| Noise Level (`σ`) | Dataset | Avg PSNR (dB) ↑ | Avg SSIM ↑ |
| :---: | :--- | :---: | :---: |
| **15** | CBSD68 | **34.2542** | **0.9343** |
| **25** | CBSD68 | **31.6278** | **0.8924** |
| **50** | CBSD68 | **28.4270** | **0.8105** |

### Low-Light Image Enhancement (Paired & Unpaired Benchmarks)
| Benchmark | Setting | Images | Avg PSNR (dB) ↑ | Avg SSIM ↑ | Avg NIQE ↓ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **MIT-Adobe FiveK** | Paired | 500 | **24.2760** | **0.8977** | — |
| **LOLv2-Synthetic** | Paired | 100 | **23.4241** | **0.9026** | — |
| **LOLv2-Real** | Paired | 100 | **21.9646** | **0.8148** | — |
| **LOLv1** | Paired | 15 | **20.8925** | **0.7856** | — |
| **DICM / LIME / MEF / NPE / VV** | Unpaired (No-GT) | 128 | — | — | **3.9296** |

### Single-Image Motion Deblurring (GoPro)
| Benchmark | Images | Avg PSNR (dB) ↑ | Avg SSIM ↑ |
| :--- | :---: | :---: | :---: |
| **GoPro** | 1,111 | **30.0383** | **0.8980** |

---

## 🧪 Metric Verification

You can independently verify PSNR and SSIM (standard 11×11 Gaussian window, `σ = 1.5`) directly on the downloaded visual archives using `evaluate_results.py`:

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

## 🗂️ Repository Structure

```text
GAMDFormer/
├── assets/                  # Curated side-by-side visual comparisons (SIDD, LOLv1, GoPro)
├── evaluate_results.py      # Standalone PSNR & SSIM verification script
├── requirements.txt         # Minimal evaluation dependencies
├── LICENSE                  # MIT License
└── README.md
```

---

## 📝 Citation

If you find **GAMDFormer** useful in your research, please consider citing:

```bibtex
@article{gamdformer2026,
  title   = {GAMDFormer: A Gated Attention Modulation Transformer with Dual-Domain Interaction for Image Restoration},
  author  = {Das, Debashis and Maji, Suman Kumar},
  journal = {arXiv preprint},
  year    = {2026}
}
```

## 📄 License

This repository is released under the [MIT License](LICENSE).
