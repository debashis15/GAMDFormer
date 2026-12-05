#!/usr/bin/env python3
"""Standalone PSNR and MATLAB-standard 11x11 Gaussian SSIM evaluator for released visual results."""
import argparse
import csv
import math
import os
from glob import glob

import cv2
import numpy as np
from natsort import natsorted
from tqdm import tqdm


def calculate_psnr(img1, img2):
    if img1.shape != img2.shape:
        raise ValueError(f"Shape mismatch: {img1.shape} vs {img2.shape}")
    diff = img1.astype(np.float64) - img2.astype(np.float64)
    mse = np.mean(diff ** 2)
    if mse == 0:
        return float("inf")
    return 20.0 * math.log10(255.0 / math.sqrt(mse))


def _ssim_channel(img1, img2):
    c1 = (0.01 * 255.0) ** 2
    c2 = (0.03 * 255.0) ** 2
    img1 = img1.astype(np.float64)
    img2 = img2.astype(np.float64)
    kernel = cv2.getGaussianKernel(11, 1.5)
    window = np.outer(kernel, kernel.transpose())

    mu1 = cv2.filter2D(img1, -1, window)[5:-5, 5:-5]
    mu2 = cv2.filter2D(img2, -1, window)[5:-5, 5:-5]
    mu1_sq = mu1 ** 2
    mu2_sq = mu2 ** 2
    mu1_mu2 = mu1 * mu2
    sigma1_sq = cv2.filter2D(img1 ** 2, -1, window)[5:-5, 5:-5] - mu1_sq
    sigma2_sq = cv2.filter2D(img2 ** 2, -1, window)[5:-5, 5:-5] - mu2_sq
    sigma12 = cv2.filter2D(img1 * img2, -1, window)[5:-5, 5:-5] - mu1_mu2

    ssim_map = ((2.0 * mu1_mu2 + c1) * (2.0 * sigma12 + c2)) / (
        (mu1_sq + mu2_sq + c1) * (sigma1_sq + sigma2_sq + c2)
    )
    return float(ssim_map.mean())


def calculate_ssim(img1, img2):
    if img1.shape != img2.shape:
        raise ValueError(f"Shape mismatch: {img1.shape} vs {img2.shape}")
    if img1.ndim == 2:
        return _ssim_channel(img1, img2)
    return float(np.mean([_ssim_channel(img1[:, :, c], img2[:, :, c]) for c in range(img1.shape[2])]))


def list_images(directory):
    exts = ("*.png", "*.jpg", "*.jpeg", "*.bmp", "*.tif")
    files = []
    for ext in exts:
        files.extend(glob(os.path.join(directory, ext)))
    return natsorted(files)


def main():
    parser = argparse.ArgumentParser(description="Verify PSNR and SSIM on released restored visuals")
    parser.add_argument("--pred_dir", required=True, type=str, help="Folder of restored images")
    parser.add_argument("--gt_dir", required=True, type=str, help="Folder of ground-truth images")
    parser.add_argument("--report_dir", default="./reports", type=str, help="Folder to save report.txt and report.csv")
    args = parser.parse_args()

    pred_files = list_images(args.pred_dir)
    gt_files = list_images(args.gt_dir)
    if not pred_files:
        raise FileNotFoundError(f"No images found in {args.pred_dir}")
    if len(pred_files) != len(gt_files):
        raise ValueError(f"Count mismatch: {len(pred_files)} pred vs {len(gt_files)} gt")

    os.makedirs(args.report_dir, exist_ok=True)
    records = []
    for p_path, g_path in tqdm(zip(pred_files, gt_files), total=len(pred_files)):
        pred = cv2.imread(p_path)
        gt = cv2.imread(g_path)
        if pred is None or gt is None:
            continue
        psnr_val = calculate_psnr(gt, pred)
        ssim_val = calculate_ssim(gt, pred)
        records.append((os.path.basename(p_path), psnr_val, ssim_val))

    avg_psnr = float(np.mean([r[1] for r in records]))
    avg_ssim = float(np.mean([r[2] for r in records]))

    txt_path = os.path.join(args.report_dir, "report.txt")
    with open(txt_path, "w") as f:
        f.write(f"{'Image':<35} {'PSNR (dB)':>12} {'SSIM':>12}\n")
        f.write("-" * 61 + "\n")
        for name, p, s in records:
            f.write(f"{name:<35} {p:>12.4f} {s:>12.4f}\n")
        f.write("-" * 61 + "\n")
        f.write(f"{'AVERAGE':<35} {avg_psnr:>12.4f} {avg_ssim:>12.4f}\n")

    csv_path = os.path.join(args.report_dir, "report.csv")
    with open(csv_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["image", "psnr", "ssim"])
        for name, p, s in records:
            writer.writerow([name, f"{p:.4f}", f"{s:.4f}"])
        writer.writerow(["AVERAGE", f"{avg_psnr:.4f}", f"{avg_ssim:.4f}"])

    print(f"Evaluated {len(records)} pairs | Avg PSNR: {avg_psnr:.4f} dB | Avg SSIM: {avg_ssim:.4f}")
    print(f"Saved report to {txt_path} and {csv_path}")


if __name__ == "__main__":
    main()
