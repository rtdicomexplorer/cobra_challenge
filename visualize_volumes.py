
import SimpleITK as sitk
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

CASE_DIR = Path(
    r"C:\repos\2027\cobra_challenge"
    r"\COBRA2026_Train\A\A002"
)

files = [
    "cbct_clinical.mha",
    "cbct_rtk.mha",
    "ct_def_masked.mha",
]

fig, axes = plt.subplots(1, 3, figsize=(16, 6))

for ax, filename in zip(axes, files):

    image = sitk.ReadImage(str(CASE_DIR / filename))
    volume = sitk.GetArrayFromImage(image)

    # Central axial slice
    slice_index = volume.shape[0] // 2
    slice_image = volume[slice_index]

    ax.imshow(
        slice_image,
        cmap="gray",
        vmin=-1000,
        vmax=1500
    )

    ax.set_title(filename)
    ax.axis("off")

plt.tight_layout()
plt.show()
