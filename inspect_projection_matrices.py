
from pathlib import Path
import xml.etree.ElementTree as ET
import numpy as np

CASE_DIR = Path(
    r"C:\repos\2027\cobra_challenge"
    r"\COBRA2026_Train\A\A002"
)

root = ET.parse(
    CASE_DIR / "geometry.xml"
).getroot()

projections = root.findall("Projection")

matrices = []

for p in projections:

    matrix_text = p.findtext("Matrix")

    values = np.fromstring(
        matrix_text,
        sep=" "
    )

    if len(values) != 12:
        raise ValueError(
            f"Expected 12 matrix elements, got {len(values)}"
        )

    matrices.append(values.reshape(3, 4))

matrices = np.stack(matrices)

print("Matrix array shape:", matrices.shape)

# Compare the repeated views.
for i, j in [(2, 3), (354, 355)]:

    difference = matrices[i] - matrices[j]

    print(f"\nProjection {i} versus {j}")
    print("Maximum absolute matrix difference:",
          np.abs(difference).max())

    print("Matrices identical:",
          np.array_equal(matrices[i], matrices[j]))


# Count unique geometric matrices.
unique_matrices = []

for matrix in matrices:

    if not any(
        np.allclose(matrix, existing, atol=1e-10)
        for existing in unique_matrices
    ):
        unique_matrices.append(matrix)

print("\nUnique geometric matrices:",
      len(unique_matrices))

print("Geometrically repeated views:",
      len(matrices) - len(unique_matrices))
