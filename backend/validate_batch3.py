
import json
from pathlib import Path

file_path = Path(__file__).parent / "batch3_startups.json"

required_fields = {
    "name",
    "description",
    "category",
    "industry",
    "area",
    "address",
    "latitude",
    "longitude",
    "logo_url",
    "website_url",
    "careers_url"
}

allowed_industries = {
    "SaaS",
    "AI",
    "Enterprise Software",
    "Automation",
    "Developer Tools",
    "Software Development"
}

with open(file_path, "r", encoding="utf-8") as file:
    companies = json.load(file)

errors = []
names = []

if len(companies) != 25:
    errors.append(f"Expected 25 companies, found {len(companies)}")

for index, company in enumerate(companies, start=1):
    missing = required_fields - set(company.keys())

    if missing:
        errors.append(f"Record {index}: Missing fields {missing}")

    if company.get("category") != "Startup":
        errors.append(f"Record {index}: Category must be Startup")

    if company.get("industry") not in allowed_industries:
        errors.append(
            f"Record {index}: Invalid industry {company.get('industry')}"
        )

    name = company.get("name", "").strip()

    if not name:
        errors.append(f"Record {index}: Company name is empty")
    else:
        names.append(name.lower())

if len(names) != len(set(names)):
    errors.append("Duplicate company names found")

if errors:
    print("\nBATCH 3 VALIDATION FAILED")
    for error in errors:
        print("-", error)
else:
    print("\nBATCH 3 VALIDATION PASSED!")
    print("Total companies:", len(companies))
    print("Category: Startup")
    print("Unique company names:", len(set(names)))
    print("JSON structure: Valid")

