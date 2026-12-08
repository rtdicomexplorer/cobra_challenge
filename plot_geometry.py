
from pathlib import Path
import xml.etree.ElementTree as ET
import numpy as np
import matplotlib.pyplot as plt

CASE_DIR = Path(
    r"C:\repos\2027\cobra_challenge"
    r"\COBRA2026_Train\A\A002"
)

root = ET.parse(CASE_DIR / "geometry.xml").getroot()

angles = []
offset_x = []
offset_y = []

for p in root.findall("Projection"):

    angles.append(float(p.findtext("GantryAngle")))
    offset_x.append(float(p.findtext("ProjectionOffsetX")))
    offset_y.append(float(p.findtext("ProjectionOffsetY")))

angles = np.array(angles)
offset_x = np.array(offset_x)
offset_y = np.array(offset_y)

# Unwrap angles
angles_unwrapped = np.rad2deg(
    np.unwrap(np.deg2rad(angles))
)

increments = np.diff(angles_unwrapped)

# Find consecutive repeated or nearly repeated angles
duplicate_indices = np.where(
    np.abs(increments) < 1e-5
)[0]

print("Repeated-angle pairs:", duplicate_indices.tolist())

print("\nRepeated angle details:")

for i in duplicate_indices:
    print(
        f"Projections {i} and {i+1}: "
        f"{angles[i]:.8f}, {angles[i+1]:.8f}"
    )

# Plot
fig, axes = plt.subplots(2, 2, figsize=(13, 9))

axes[0, 0].plot(angles_unwrapped)
axes[0, 0].set_title("Unwrapped gantry angle")
axes[0, 0].set_xlabel("Projection index")
axes[0, 0].set_ylabel("Angle (degrees)")
axes[0, 0].grid()

axes[0, 1].plot(increments, ".-")
axes[0, 1].set_title("Angular increments")
axes[0, 1].set_xlabel("Projection index")
axes[0, 1].set_ylabel("Degrees")
axes[0, 1].grid()

axes[1, 0].plot(offset_x, label="Offset X")
axes[1, 0].plot(offset_y, label="Offset Y")
axes[1, 0].set_title("Detector offsets")
axes[1, 0].set_xlabel("Projection index")
axes[1, 0].set_ylabel("Offset (mm)")
axes[1, 0].legend()
axes[1, 0].grid()

axes[1, 1].scatter(offset_x, offset_y, c=angles_unwrapped)
axes[1, 1].set_title("Detector offset trajectory")
axes[1, 1].set_xlabel("Offset X (mm)")
axes[1, 1].set_ylabel("Offset Y (mm)")
axes[1, 1].grid()

plt.tight_layout()
plt.show()

# Detailed angular sampling diagnostics

print("\n========== ANGULAR DIAGNOSTICS ==========")

print("Number of projections:", len(angles))
print("First recorded angle:", angles[0])
print("Last recorded angle:", angles[-1])

print("Angular coverage:",
      angles_unwrapped[-1] - angles_unwrapped[0])

print("Mean increment:", np.mean(increments))
print("Median increment:", np.median(increments))
print("Minimum increment:", np.min(increments))
print("Maximum increment:", np.max(increments))
print("Standard deviation:", np.std(increments))

# Investigate very small increments
for tolerance in [1e-5, 1e-3, 0.01, 0.05, 0.1]:

    indices = np.where(
        np.abs(increments) < tolerance
    )[0]

    print(
        f"\nIncrements below {tolerance} degrees: "
        f"{len(indices)}"
    )

    for i in indices:
        print(
            f"  Projection {i} -> {i+1}: "
            f"{angles[i]:.8f} -> {angles[i+1]:.8f} "
            f"(increment={increments[i]:.8f})"
        )

# Distribution of increments
print("\nIncrement percentiles:")

for percentile in [0, 5, 25, 50, 75, 95, 100]:
    print(
        f"{percentile}%: "
        f"{np.percentile(increments, percentile):.6f}"
    )

# Investigate offset variation
print("\nOffset statistics:")

for name, values in [
    ("X", offset_x),
    ("Y", offset_y)
]:
    print(
        name,
        "min:", values.min(),
        "max:", values.max(),
        "mean:", values.mean(),
        "std:", values.std()
    )

# Print the complete XML elements for selected projections

tree = ET.parse(CASE_DIR / "geometry.xml")
root = tree.getroot()

projection_elements = root.findall("Projection")

indices_to_inspect = [2, 3, 354, 355]

for idx in indices_to_inspect:

    print("\n" + "=" * 60)
    print(f"PROJECTION {idx}")
    print("=" * 60)

    element = projection_elements[idx]

    print(
        ET.tostring(
            element,
            encoding="unicode"
        )
    )
