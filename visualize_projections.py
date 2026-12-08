
import SimpleITK as sitk
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

case_dir = Path(
    r"C:\repos\2027\cobra_challenge"
    r"\COBRA2026_Train\A\A002"
)

path = case_dir / "projections.mha"

print("Loading projections...")

image = sitk.ReadImage(str(path))
projections = sitk.GetArrayFromImage(image)

print("Array shape:", projections.shape)
print("Data type:", projections.dtype)
print("Minimum:", projections.min())
print("Maximum:", projections.max())
print("Mean:", projections.mean())

# Select projection indices
indices = [0, 89, 178, 267, 355]

fig, axes = plt.subplots(1, 5, figsize=(18, 5))

for ax, idx in zip(axes, indices):

    ax.imshow(
        projections[idx],
        cmap="gray"
    )

    ax.set_title(f"Projection {idx}")
    ax.axis("off")

plt.suptitle("COBRA A002 - Clinical Projections")
plt.tight_layout()
plt.show()
