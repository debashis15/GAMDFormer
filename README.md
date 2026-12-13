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
  <a href="#code--pretrained-weights">Code &amp; Weights</a> •
  <a href="#citation">Citation</a>
</p>

</div>

---

## Abstract

Restoring a clean image from a degraded observation is fundamentally ill-posed: a unified restoration framework must suppress complex sensor noise, recover under-exposed low-light content, and invert severe motion blur across diverse consumer imaging scenarios. **GAMDFormer** addresses these challenges with a hierarchical encoder–decoder transformer that couples gated channel-spatial attention modulation with dual-domain spatial–frequency interaction.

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

## Code & Pretrained Weights

- **Training & Testing Code:** *Coming soon.*
- **Pretrained Weights:** *Coming soon.*
- **Additional Benchmarks & Results:** *Coming soon.*

---

## Citation

If you find **GAMDFormer** useful in your research, please cite our IEEE TCE paper:

```bibtex
@ARTICLE{11839654,
  author={Das, Debashis and Maji, Suman Kumar},
  journal={IEEE Transactions on Consumer Electronics}, 
  title={A Gated Attention Modulation Transformer with Dual-Domain Interaction for Image Restoration}, 
  year={2026},
  volume={},
  number={},
  pages={1-1},
  keywords={Image restoration;PSNR;Modeling;Transformers;Frequency;Lighting;Image denoising;Noise reduction;Computers;Conferences;Gated attention;image deblurring;image denoising;low-light image enhancement;spatial–frequency feature fusion},
  doi={10.1109/TCE.2026.3761839}}

```

## License

This repository is released under the [MIT License](LICENSE).
