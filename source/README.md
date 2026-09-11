# CAD generator

`build_spark_wall.py` rebuilds the printable STLs, `docs/geometry_validation.json`, and `docs/twin_spark_wall_assembly.glb`.

Millimetres. Closed-solid, assembly-interference, envelope and front-air-zone checks run before files are written. A failure aborts; it does not emit a partial mesh set.

## Setup

Python 3.11+ recommended.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python build_spark_wall.py
```

STLs land in `../print/`. The geometry report and combined GLB land in `../docs/`.

Changing geometry makes the existing slice reports, previews, drilling template, independent audit and `SHA256SUMS.txt` stale until those are regenerated and checked. This script does not write G-code, 3MF project files, images or the hole template.
