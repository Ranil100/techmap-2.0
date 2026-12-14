
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


# Common company fields
class CompanyBase(BaseModel):

    name: str = Field(
        min_length=2,
        max_length=150
    )

    description: str | None = None

    category: Literal["Startup", "MNC"]

    industry: str = Field(
        min_length=2,
        max_length=100
    )

    area: str | None = Field(
        default=None,
        max_length=100
    )

    address: str | None = None

    latitude: float | None = Field(
        default=None,
        ge=-90,
        le=90
    )

    longitude: float | None = Field(
        default=None,
        ge=-180,
        le=180
    )

    logo_url: str | None = None

    website_url: str | None = None

    careers_url: str | None = None


# Schema for creating a company
class CompanyCreate(CompanyBase):
    pass


# Schema for updating a company
class CompanyUpdate(BaseModel):

    name: str | None = Field(
        default=None,
        min_length=2,
        max_length=150
    )

    description: str | None = None

    category: Literal["Startup", "MNC"] | None = None

    industry: str | None = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    area: str | None = Field(
        default=None,
        max_length=100
    )

    address: str | None = None

    latitude: float | None = Field(
        default=None,
        ge=-90,
        le=90
    )

    longitude: float | None = Field(
        default=None,
        ge=-180,
        le=180
    )

    logo_url: str | None = None

    website_url: str | None = None

    careers_url: str | None = None


# Schema for returning company information
class CompanyResponse(CompanyBase):

    model_config = ConfigDict(from_attributes=True)

    id: int

    verified: bool

    created_at: datetime

    updated_at: datetime
