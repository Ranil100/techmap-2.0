
import json
from pathlib import Path

BASE_DIR = Path(__file__).parent

batch_files = [
    "batch1_startups.json",
    "batch2_startups.json",
    "batch3_startups.json",
    "batch4_mncs.json"
]

all_companies = []

# Load and combine all batches
for filename in batch_files:
    file_path = BASE_DIR / filename

    with open(file_path, "r", encoding="utf-8") as file:
        companies = json.load(file)

    print(f"Loaded {len(companies)} companies from {filename}")

    all_companies.extend(companies)


# Global validation
errors = []

if len(all_companies) != 100:
    errors.append(
        f"Expected 100 companies, found {len(all_companies)}"
    )

startup_count = sum(
    1 for company in all_companies
    if company.get("category") == "Startup"
)

mnc_count = sum(
    1 for company in all_companies
    if company.get("category") == "MNC"
)

if startup_count != 75:
    errors.append(f"Expected 75 startups, found {startup_count}")

if mnc_count != 25:
    errors.append(f"Expected 25 MNCs, found {mnc_count}")


# Check duplicate company names
names = [
    company.get("name", "").strip().lower()
    for company in all_companies
]

if "" in names:
    errors.append("One or more company names are empty")

if len(names) != len(set(names)):
    errors.append("Duplicate company names found")


# Stop if validation fails
if errors:
    print("\nGLOBAL VALIDATION FAILED!")

    for error in errors:
        print("-", error)

    raise SystemExit(1)


# Save final JSON
output_path = BASE_DIR / "companies_data.json"

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(
        all_companies,
        file,
        indent=4,
        ensure_ascii=False
    )

print("\nGLOBAL VALIDATION PASSED!")
print("Total companies:", len(all_companies))
print("Startups:", startup_count)
print("MNCs:", mnc_count)
print("Duplicate names: None")
print("\nFinal file created:", output_path.name)
