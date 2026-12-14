
import json
from pathlib import Path

BASE_DIR = Path(__file__).parent
FILE_PATH = BASE_DIR / "companies_data.json"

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

allowed_categories = {"Startup", "MNC"}

allowed_industries = {
    "SaaS",
    "AI",
    "Enterprise",
    "Enterprise Software",
    "Automation",
    "Developer Tools",
    "Software Development"
}

errors = []

# Load final JSON
try:
    with open(FILE_PATH, "r", encoding="utf-8") as file:
        companies = json.load(file)
except (FileNotFoundError, json.JSONDecodeError) as error:
    print("Unable to load companies_data.json:", error)
    raise SystemExit(1)


# Check total records
if not isinstance(companies, list):
    print("VALIDATION FAILED: JSON root must be a list.")
    raise SystemExit(1)

if len(companies) != 100:
    errors.append(f"Expected 100 companies, found {len(companies)}")


# Count categories
startup_count = 0
mnc_count = 0

names = []

for index, company in enumerate(companies, start=1):

    if not isinstance(company, dict):
        errors.append(f"Record {index}: Must be a JSON object")
        continue

    # Required fields
    missing_fields = required_fields - set(company.keys())

    if missing_fields:
        errors.append(
            f"Record {index}: Missing fields {sorted(missing_fields)}"
        )

    # Company name
    name = company.get("name")

    if not isinstance(name, str) or not name.strip():
        errors.append(f"Record {index}: Invalid company name")
    else:
        names.append(name.strip().lower())

    # Category
    category = company.get("category")

    if category not in allowed_categories:
        errors.append(
            f"Record {index}: Invalid category '{category}'"
        )
    elif category == "Startup":
        startup_count += 1
    elif category == "MNC":
        mnc_count += 1

    # Industry
    industry = company.get("industry")

    if industry not in allowed_industries:
        errors.append(
            f"Record {index}: Invalid industry '{industry}'"
        )

    # Website URL
    website = company.get("website_url")

    if website is not None:
        if not isinstance(website, str) or not website.startswith(
            ("https://", "http://")
        ):
            errors.append(
                f"Record {index}: Invalid website URL"
            )


# Check category totals
if startup_count != 75:
    errors.append(f"Expected 75 startups, found {startup_count}")

if mnc_count != 25:
    errors.append(f"Expected 25 MNCs, found {mnc_count}")


# Check duplicate names
if len(names) != len(set(names)):
    errors.append("Duplicate company names found")


# Final result
if errors:
    print("\nFINAL DATA VALIDATION FAILED!")

    for error in errors:
        print("-", error)

else:
    print("\nFINAL DATA VALIDATION PASSED!")
    print("--------------------------------")
    print("Total companies:", len(companies))
    print("Startups:", startup_count)
    print("MNCs:", mnc_count)
    print("Unique company names:", len(names))
    print("Required fields: Present")
    print("Categories: Valid")
    print("Industries: Valid")
    print("Website URL format: Valid")
    print("--------------------------------")
