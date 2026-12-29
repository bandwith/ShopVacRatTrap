import argparse
import json
import os
import subprocess

# Constants
MODELS_DIR = "3d_models"
SCAD_EXTENSION = ".scad"
STL_EXTENSION = ".stl"
OPENSCAD_COMMAND = "openscad"
MANIFEST_FILE = os.path.join(MODELS_DIR, "parts_manifest.json")


def load_manifest() -> dict:
    """Load the single source of truth parts manifest."""
    with open(MANIFEST_FILE, encoding="utf-8") as f:
        return json.load(f)


# Library files that only define modules/constants and have no top-level
# geometry, so they must never be rendered to STL.
MODULE_ONLY_FILES = tuple(load_manifest()["library_files"])


def _is_module_only(file_path: str) -> bool:
    """True if the given SCAD path is a non-renderable library file."""
    base = os.path.basename(file_path)
    if base in MODULE_ONLY_FILES:
        return True
    # assembly.scad is a visualization assembly, not a printed part
    if base == "assembly.scad":
        return True
    return False


def get_all_scad_files():
    """Get a sorted list of all SCAD files (excluding module-only library files)."""
    return sorted(
        os.path.join(MODELS_DIR, file)
        for file in os.listdir(MODELS_DIR)
        if file.endswith(SCAD_EXTENSION) and not _is_module_only(file)
    )


def generate_build_report():
    """Generate a build report for the STL files from the manifest."""
    report = []
    report.append("# STL Build Report")
    report.append("")
    report.append("| Part | Qty | SCAD File | STL File | Description |")
    report.append("|------|-----|-----------|----------|-------------|")
    for part in load_manifest()["parts"]:
        scad = os.path.basename(part["scad_file"])
        stl = os.path.basename(part["stl_file"])
        report.append(
            f"| {part['name']} | {part['quantity']} | {scad} | {stl} | {part['description']} |"
        )

    report.append("")
    report.append(
        "`tests/test_3d_models.py` checks that each part is one closed solid that stands on the print bed and needs no supports."
    )
    with open(os.path.join(MODELS_DIR, "build_report.md"), "w") as f:
        f.write("\n".join(report) + "\n")


def _corners(stl_file):
    """Corner points of an ASCII STL. OpenSCAD runs differ in the order and split of flat faces."""
    with open(stl_file, encoding="utf-8") as f:
        return {line.strip() for line in f if line.strip().startswith("vertex")}


def build_stl_files(scad_files):
    """Generate STL files from a list of SCAD files. Files with the same shape stay untouched."""
    for scad_file in scad_files:
        stl_file = scad_file.replace(SCAD_EXTENSION, STL_EXTENSION)
        new_file = stl_file.replace(STL_EXTENSION, ".new" + STL_EXTENSION)
        print(f"Generating {stl_file} from {scad_file}...")
        try:
            subprocess.run(
                [OPENSCAD_COMMAND, "-o", new_file, scad_file],
                check=True,
                capture_output=True,
                text=True,
            )
        except FileNotFoundError:
            print(
                f"Error: '{OPENSCAD_COMMAND}' command not found. "
                "Please ensure OpenSCAD is installed and in your PATH."
            )
            exit(1)
        except subprocess.CalledProcessError as e:
            print(f"Error generating {stl_file} from {scad_file}:")
            print(f"Stdout: {e.stdout}")
            print(f"Stderr: {e.stderr}")
            exit(1)
        if os.path.exists(stl_file) and _corners(stl_file) == _corners(new_file):
            os.remove(new_file)
        else:
            os.replace(new_file, stl_file)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="STL Generator Helper")
    parser.add_argument("--generate-report", action="store_true", help="Generate build report")
    parser.add_argument(
        "--build",
        nargs="*",
        help="Build STL files from a list of SCAD files. If no files are provided, all SCAD files will be built.",
    )

    args = parser.parse_args()

    if args.generate_report:
        generate_build_report()
    elif args.build is not None:
        if not args.build:
            scad_files = get_all_scad_files()
        else:
            scad_files = args.build
        build_stl_files(scad_files)
        generate_build_report()
