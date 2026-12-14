
from datetime import datetime

from sqlalchemy import (
    String,
    Text,
    Float,
    Boolean,
    DateTime,
    CheckConstraint,
    func,
)

from sqlalchemy.orm import Mapped, mapped_column

from app.base import Base


class Company(Base):
    __tablename__ = "companies"

    __table_args__ = (
        CheckConstraint(
            "category IN ('Startup', 'MNC')",
            name="valid_company_category"
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        String(150),
        unique=True,
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    category: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        index=True
    )

    industry: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        index=True
    )

    area: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
        index=True
    )

    address: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    latitude: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    longitude: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    logo_url: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    website_url: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    careers_url: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    verified: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
        server_default="false"
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )
