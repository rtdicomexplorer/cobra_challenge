
from pathlib import Path
import xml.etree.ElementTree as ET
import numpy as np

CASE_DIR = Path(
    r"C:\repos\2027\cobra_challenge"
    r"\COBRA2026_Train\A\A002"
)

xml_path = CASE_DIR / "geometry.xml"

tree = ET.parse(xml_path)
root = tree.getroot()

projections = root.findall("Projection")

angles = []
offset_x = []
offset_y = []
matrices = []

for projection in projections:

    angles.append(
        float(projection.findtext("GantryAngle"))
    )

    offset_x.append(
        float(projection.findtext("ProjectionOffsetX"))
    )

    offset_y.append(
        float(projection.findtext("ProjectionOffsetY"))
    )

    matrix_text = projection.findtext("Matrix")

    matrix = np.fromstring(matrix_text, sep=" ")

    if matrix.size == 12:
        matrices.append(matrix.reshape(3, 4))
    else:
        raise ValueError("Unexpected projection matrix size")

angles = np.asarray(angles)
offset_x = np.asarray(offset_x)
offset_y = np.asarray(offset_y)

# Unwrap angles to handle crossing 0/360 degrees
angles_unwrapped = np.rad2deg(
    np.unwrap(np.deg2rad(angles))
)

angle_steps = np.diff(angles_unwrapped)

print("Number of projection matrices:", len(matrices))

print("\n--- GANTRY ANGLES ---")
print("First angles:", angles[:5])
print("Last angles:", angles[-5:])
print("Raw min/max:", angles.min(), angles.max())
print(
    "Unwrapped angular span:",
    angles_unwrapped[-1] - angles_unwrapped[0]
)

print("\n--- ANGULAR INCREMENTS ---")
print("Mean:", np.mean(angle_steps))
print("Std:", np.std(angle_steps))
print("Minimum:", np.min(angle_steps))
print("Maximum:", np.max(angle_steps))

print("\n--- DETECTOR OFFSETS ---")
print("Offset X range:", offset_x.min(), offset_x.max())
print("Offset Y range:", offset_y.min(), offset_y.max())

print("\n--- FIRST PROJECTION MATRIX ---")
print(matrices[0])

print("\n--- LAST PROJECTION MATRIX ---")
print(matrices[-1])

print("\n--- PROJECTION MATRIX SHAPE ---")
print(np.asarray(matrices).shape)
