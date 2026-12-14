
from app.database import SessionLocal
from app.models.company import Company
from sqlalchemy import func

db = SessionLocal()

try:
    total = db.query(Company).count()

    print("\nEXISTING DATABASE STATUS")
    print("------------------------")
    print("Total companies:", total)

    categories = (
        db.query(Company.category, func.count(Company.id))
        .group_by(Company.category)
        .all()
    )

    for category, count in categories:
        print(f"{category}: {count}")

    print("\nExisting company names:")

    companies = db.query(Company).order_by(Company.name).all()

    for company in companies:
        print("-", company.name)

finally:
    db.close()
