> **⚠️ Work in Progress ⚠️**
>
> This project is under active development. The documentation, features, and hardware recommendations are subject to change. Please check back for updates.

# Project Overview: ShopVac Rat Trap

This project implements a professional-grade, IoT-based rodent control system. It is one unit with one power cord: a printed tube, a switched outlet for the vacuum and three plug-in sensors.

## Key Technologies:
*   **Hardware:** M5Stack Atom Socket with Atom Lite (ESP32), ToF, TMOS PIR and 6-DoF units, Grove cables.
*   **Firmware:** ESPHome for ESP32 configuration and logic.
*   **Software:** Python for Bill of Materials (BOM) management, component sourcing automation, and other utility scripts.
*   **3D Modeling:** OpenSCAD for designing 3D printable enclosures and trap components.
*   **Automation:** GitHub Actions for continuous integration, BOM validation, and automated pricing updates.

## Architecture:
The system employs a multi-sensor detection logic (distance, body heat and vibration must all agree) to minimize false positives. The ESPHome configuration is modularized for maintainability. Automated workflows handle BOM validation, component availability checks, and pricing updates, including creating GitHub issues for critical changes.

# Building and Running

## Prerequisites:
*   Access to a 3D printer.
*   ESPHome development environment.

## Python Environment Setup:
The project uses Python for various scripts, particularly for BOM management.
1.  **Create the virtual environment and install dependencies:**
    ```bash
    uv sync                    # add --group firmware for ESPHome
    ```
2.  **Activate the virtual environment:**
    *   On Linux/macOS:
        ```bash
        source .venv/bin/activate
        ```
    *   On Windows:
        ```bash
        .venv\Scripts\activate
        ```

## ESPHome Firmware:
The ESPHome configurations define the device's behavior and sensor logic.
*   **Configuration:** `esphome/rat-trap.yaml`
To build and flash the firmware, you will need to use the ESPHome command-line tool or dashboard, following standard ESPHome procedures.

## Testing:
*   **Python Tests:** Unit tests for Python scripts are written using `pytest`.
    To run all Python tests from the project root:
    ```bash
    pytest
    ```
*   **Automated Testing:** GitHub Actions workflows (e.g., `bom-validation.yml`) automatically run tests as part of the CI/CD pipeline.

# Development Conventions

## Code Quality and Formatting:
The project enforces code quality and formatting using [prek](https://prek.j178.dev) hooks (a Rust-based drop-in replacement for pre-commit):
*   **Python:** `ruff-check` (linting) and `ruff-format` (formatting), adhering to PEP 8, type hinting, and requiring docstrings.
*   **YAML:** `yamllint` and `yamlfmt` for linting and formatting YAML files. ESPHome YAML files are specifically excluded from generic YAML checks due to their unique syntax.
*   **General:** Hooks for trailing whitespace, end-of-file newlines, and checking JSON/TOML files.
*   **OpenSCAD:** Emphasis on modularity, parameterization, clear comments, and descriptive naming for 3D models.
*   **Python Syntax:** `pyupgrade` ensures Python 3.11+ syntax.

## Security:
*   The Security Scan workflow runs Trivy, which checks the repository for committed secrets.

## Dependency Management:
*   Dependencies are declared in `pyproject.toml` (with `dev`, `firmware` and `docs` groups) and locked in `uv.lock`. The `uv-lock` prek hook fails if the lockfile is stale.

## Automated Processes:
*   **GitHub Actions:** Extensive use of GitHub Actions for:
    *   Scheduled BOM validation and monitoring.
    *   Automated pricing updates for components via Mouser API.
    *   Generation of purchase files.
    *   Creation of GitHub issues for component availability and significant price changes.

## Contribution Workflow:
Contributions are welcomed via a standard fork-and-pull request model. Contributors are expected to:
1.  Fork the repository and clone it locally.
2.  Create a new branch for their changes.
3.  Make changes and commit with clear, descriptive messages.
4.  Push the branch to their fork.
5.  Open a pull request, explaining the changes and referencing any relevant issues.
6.  Add corresponding tests for new Python functionality.
