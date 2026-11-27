import pandas as pd

from pathlib import Path
from evidently import Report
from evidently.presets import DataDriftPreset

PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Load reference data
reference_path = PROJECT_ROOT / "monitoring" / "evidently" / "reference_data.csv"

reference_data = pd.read_csv(reference_path)

# Load current data
current_path = PROJECT_ROOT / "monitoring" / "evidently" / "current_data.csv"

current_data = pd.read_csv(current_path)

# Validate datasets
print("Reference shape:", reference_data.shape)
print("Current shape:", current_data.shape)

if reference_data.empty:
    raise ValueError("Reference dataset contains no records")

if current_data.empty:
    raise ValueError("Current dataset contains no records")

# Generate drift report
report = Report([DataDriftPreset()])

result = report.run(reference_data=reference_data, current_data=current_data)

# Save report
result.save_html(str(PROJECT_ROOT / "monitoring" / "evidently" / "drift_report.html"))

print("Drift report generated successfully")
