# Scripts

Run the scripts from the root of the repository. They use only the Python standard library.

## `build.py`: print files

This script makes the STL files and `3d_models/build_report.md` from the OpenSCAD sources. It needs OpenSCAD.

```bash
python .github/scripts/build.py --build                          # all printable parts
python .github/scripts/build.py --build 3d_models/bait_cap.scad  # one part
python .github/scripts/build.py --generate-report                # only the report
```

If the shape of a part did not change, the script keeps the old file. On GitHub, `stl-generation.yml` builds all parts. It fails if a committed file is out of date.
