# Task 1 — Design Architecture

## Project
Demo Web Deployment (Simulated). This is a fictional practice exercise, not a real client deployment.

## Files
- `architecture_diagram.png` — test architecture with identity, storage and network boundaries.
- `original_practice_data.csv` — preserved copy of the supplied source CSV.
- `working_output.csv` — working copy; original five fields and values retained.
- `validation-results.csv` — completed validation template (T01–T03).
- `validation_log.txt` — expected and observed results with constraints.\n- `validate_task1.py` — reproducible Python validation script.
- `data_dictionary.csv` — supplied field definitions.
- `mock-input.json` — supplied mock JSON input.
- `README.md` — setup, assumptions and limitations.
- `task1_report.docx` — concise submission report.

## Architecture
The diagram describes a simulated browser-to-demo-app flow. A demo identity boundary protects access, a network boundary represents HTTPS ingress, and a storage boundary separates the original input from the working copy. Validation runs before data is accepted into the working output.

## Reproduce
1. Use Python 3.10+ with pandas installed (matplotlib is only needed to regenerate the diagram).
2. Keep the supplied input files in the same folder as the validation script or use the provided CSV outputs.
3. Run `python validate_task1.py` in this folder to recreate the working output and validation CSV.
4. Inspect `validation-results.csv`; all three cases should show PASS.

## Input fields and units
- `component`: fictional component category.
- `environment`: fictional environment label.
- `requests`: request count (whole number).
- `storage_gb`: storage amount in GB.
- `unit_cost`: supplied unit-cost value; no currency or billing period is specified.

## Assumptions and decisions
- Allowed component labels are `compute`, `storage`, and `network`, based on the supplied practice data.
- Allowed environment labels are `local` and `preview`, based on the supplied practice data.
- Numeric fields must be non-negative; `requests` must be a whole number.
- The five supplied field names and units are retained. No missing values are filled.
- No cost total or deployment provider is inferred because the task does not define a pricing formula or cloud vendor.
- The original file is preserved and the working output is a separate copy.

## Limitations
- The architecture is a logical test design, not a live deployment.
- Identity, HTTPS, firewall rules, and storage controls are conceptual boundaries; no real cloud resources or authentication provider are configured.
- Sample data is synthetic/fictitious. Results do not represent production capacity, security, or cost.
