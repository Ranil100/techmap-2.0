
import json
from pathlib import Path

base_path = Path(__file__).parent

batch_files = [
    "batch1_startups.json",
    "batch2_startups.json",
    "batch3_startups.json"
]

allowed_industries = {
    "SaaS",
    "AI",
    "Enterprise Software",
    "Automation",
    "Developer Tools",
    "Software Development"
}

all_companies = []
errors = []

for filename in batch_files:
    file_path = base_path / filename

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            companies = json.load(file)

        if not isinstance(companies, list):
            errors.append(f"{filename}: JSON must contain a list")
            continue

        if len(companies) != 25:
            errors.append(
                f"{filename}: Expected 25 records, found {len(companies)}"
            )

        all_companies.extend(companies)

    except FileNotFoundError:
        errors.append(f"{filename}: File not found")
    except json.JSONDecodeError:
        errors.append(f"{filename}: Invalid JSON format")

names = []

for index, company in enumerate(all_companies, start=1):

    if company.get("category") != "Startup":
        errors.append(f"Record {index}: Category must be Startup")

    if company.get("industry") not in allowed_industries:
        errors.append(
            f"Record {index}: Invalid industry {company.get('industry')}"
        )

    name = company.get("name")

    if not isinstance(name, str) or not name.strip():
        errors.append(f"Record {index}: Invalid company name")
    else:
        names.append(name.strip().lower())

if len(all_companies) != 75:
    errors.append(
        f"Expected 75 total records, found {len(all_companies)}"
    )

if len(names) != len(set(names)):
    errors.append("Duplicate company names found across batches")

if errors:
    print("\nSTARTUP VALIDATION FAILED!")

    for error in errors:
        print("-", error)

else:
    print("\nALL STARTUP BATCHES VALIDATED!")
    print("Batch 1:", 25)
    print("Batch 2:", 25)
    print("Batch 3:", 25)
    print("Total startups:", len(all_companies))
    print("Unique company names:", len(set(names)))
    print("JSON structure: Valid")
