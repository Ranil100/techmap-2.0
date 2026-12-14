
from app.schemas.company import (
    CompanyCreate,
    CompanyUpdate
)


# Test 1: Valid company
company = CompanyCreate(
    name="Zoho",
    category="MNC",
    industry="SaaS",
    area="Chennai"
)

print("Valid company:")
print(company.model_dump())


# Test 2: Invalid category
try:
    invalid_company = CompanyCreate(
        name="Example Company",
        category="Hardware",
        industry="Electronics"
    )

except Exception as error:
    print("\nValidation error:")
    print(error)


# Test 3: Partial update
update = CompanyUpdate(
    careers_url="https://example.com/careers"
)

print("\nPartial update:")
print(update.model_dump(exclude_unset=True))
