
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models.company import Company
from app.schemas.company import (
    CompanyCreate,
    CompanyUpdate,
    CompanyResponse
)


router = APIRouter(prefix="/companies", tags=["Companies"])


# 1. GET - Get all companies with search and filters
@router.get("/", response_model=list[CompanyResponse])
def get_companies(
    search: Optional[str] = None,
    category: Optional[str] = None,
    industry: Optional[str] = None,
    area: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Company)

    if search:
        query = query.filter(Company.name.ilike(f"%{search}%"))

    if category:
        query = query.filter(Company.category == category)

    if industry:
        query = query.filter(Company.industry.ilike(f"%{industry}%"))

    if area:
        query = query.filter(Company.area.ilike(f"%{area}%"))

    return query.all()


# 2. GET - Get one company by ID
@router.get("/{company_id}", response_model=CompanyResponse)
def get_company(company_id: int, db: Session = Depends(get_db)):
    company = db.query(Company).filter(
        Company.id == company_id
    ).first()

    if not company:
        raise HTTPException(status_code=404, detail="Company not found")

    return company


# 3. POST - Add a new company
@router.post("/", response_model=CompanyResponse, status_code=201)
def create_company(
    company_data: CompanyCreate,
    db: Session = Depends(get_db)
):
    company = Company(**company_data.model_dump())

    try:
        db.add(company)
        db.commit()
        db.refresh(company)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="A company with this name may already exist"
        )

    return company


# 4. PUT - Update an existing company
@router.put("/{company_id}", response_model=CompanyResponse)
def update_company(
    company_id: int,
    company_data: CompanyUpdate,
    db: Session = Depends(get_db)
):
    company = db.query(Company).filter(
        Company.id == company_id
    ).first()

    if not company:
        raise HTTPException(status_code=404, detail="Company not found")

    update_data = company_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        if value is None and key in {"name", "category", "industry"}:
            raise HTTPException(
                status_code=422,
                detail=f"{key} cannot be null"
            )
        setattr(company, key, value)

    try:
        db.commit()
        db.refresh(company)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Could not update company due to a database constraint"
        )

    return company


# 5. DELETE - Delete a company
@router.delete("/{company_id}")
def delete_company(
    company_id: int,
    db: Session = Depends(get_db)
):
    company = db.query(Company).filter(
        Company.id == company_id
    ).first()

    if not company:
        raise HTTPException(status_code=404, detail="Company not found")

    db.delete(company)
    db.commit()

    return {
        "message": "Company deleted successfully",
        "company_id": company_id
    }
