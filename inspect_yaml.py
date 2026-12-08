
from pathlib import Path
import yaml
import xml.etree.ElementTree as ET

case_dir = Path(
    r"C:\repos\2027\cobra_challenge"
    r"\COBRA2026_Train\A\A002"
)

# YAML files
for filename in ["metadata.yaml", "reconstruction.yaml"]:

    print("\n" + "=" * 70)
    print(filename)
    print("=" * 70)

    with open(case_dir / filename, encoding="utf-8") as f:
        data = yaml.safe_load(f)

    print(yaml.safe_dump(data, sort_keys=False))


# XML structure
print("\n" + "=" * 70)
print("GEOMETRY.XML")
print("=" * 70)

tree = ET.parse(case_dir / "geometry.xml")
root = tree.getroot()

print("Root:", root.tag)
print("Attributes:", root.attrib)

# Print the XML structure without dumping the entire file
for element in root.iter():

    print(
        "Tag:", element.tag,
        "| Attributes:", element.attrib
    )

    if element.text and element.text.strip():
        print("Text:", element.text.strip()[:150])
