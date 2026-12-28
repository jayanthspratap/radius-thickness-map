"""Write a small synthetic data set."""
import os

import cv2
import numpy as np
import pandas as pd

rng = np.random.default_rng(0)
for folder in ('masks/EXAMPLE', 'axials', 'heatmaps_raw', 'res'):
    os.makedirs(folder, exist_ok=True)

# one scan, 40 axial slices
for z in range(40):
    mask = np.zeros((256, 256), np.uint8)
    cv2.ellipse(mask, (128, 128), (60 - z // 2, 34 - z // 3), 0, 0, 360, 255, -1)
    cv2.imwrite(f'masks/EXAMPLE/EXAMPLE_{z}.png', mask)
    cv2.imwrite(f'axials/EXAMPLE_{z}.png', mask // 2)

# 60 thickness maps (40 x 100 mm)
scans = [f'S{i:02d}' for i in range(60)]
for scan in scans:
    heatmap = np.zeros((40, 100), np.uint8)
    half, thickness = int(rng.integers(12, 16)), rng.uniform(9, 15)
    for y in range(40):
        row = thickness + 4 * np.sin(np.linspace(0, 3, 2 * half)) + rng.normal(0, 0.7, 2 * half)
        heatmap[y, 50 - half:50 + half] = np.clip(row, 2, 30)
    cv2.imwrite(f'heatmaps_raw/{scan}.png', heatmap)

names = scans + ['EXAMPLE']
n = len(names)
pd.DataFrame({'accession': names, 'pixel_spacing': 0.5, 'slice_thickness': 1.0}).to_csv('res/dicom_parameters.csv', index=False)
pd.DataFrame({'report_number1': names, 'side_of_ct': rng.integers(1, 3, n), 'sex': rng.integers(1, 3, n), 'bmi': rng.uniform(19, 33, n),
              'height_cm': rng.uniform(150, 195, n), 'age_at_time_of_ct': rng.integers(18, 85, n)}).to_csv('res/metadata.csv', index=False)
