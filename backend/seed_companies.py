
import json

from pathlib import Path
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.company import Company


def seed_companies():

    file_path = Path(__file__).parent / "companies_data.json"

    with open(file_path, "r", encoding="utf-8") as file:
        companies = json.load(file)

    # Validate total records
    if len(companies) != 100:
        raise ValueError(
            f"Expected exactly 100 companies, found {len(companies)}"
        )

    # Validate category distribution
    startup_count = sum(
        1 for company in companies
        if company["category"] == "Startup"
    )

    mnc_count = sum(
        1 for company in companies
        if company["category"] == "MNC"
    )

    if startup_count != 75 or mnc_count != 25:
        raise ValueError(
            f"Expected 75 Startups and 25 MNCs. "
            f"Found {startup_count} Startups and {mnc_count} MNCs."
        )

    # Validate unique company names
    names = [company["name"].strip().lower() for company in companies]

    if len(names) != len(set(names)):
        raise ValueError("Duplicate company names found in JSON.")

    db: Session = SessionLocal()

    inserted = 0
    updated = 0

    try:
        for company_data in companies:

            existing_company = (
                db.query(Company)
                .filter(
                    Company.name == company_data["name"]
                )
                .first()
            )

            if existing_company:
                for key, value in company_data.items():
                    setattr(existing_company, key, value)

                updated += 1

            else:
                new_company = Company(**company_data)

                db.add(new_company)
                inserted += 1

        db.commit()

        print("\nCompany seeding completed!")
        print(f"Inserted: {inserted}")
        print(f"Updated: {updated}")
        print(f"Total records processed: {len(companies)}")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_companies()
