# Scripts

Run them from the root of the repository. They use only the Python standard library.

## `build.py`: print files

Makes the STL files and `3d_models/build_report.md` from the OpenSCAD sources. Needs OpenSCAD.

```bash
python .github/scripts/build.py --build                          # all printable parts
python .github/scripts/build.py --build 3d_models/bait_cap.scad  # one part
python .github/scripts/build.py --generate-report                # only the report
```

A file whose shape did not change stays as it is. `stl-generation.yml` builds all parts. If someone merges a model without its new STL, it opens a pull request with it.

## `bom_audit.py`: parts list check

Checks offline that every sensor in the firmware has a part in the `BOM_*.csv` files. The tests run it too.

```bash
python .github/scripts/bom_audit.py
```
