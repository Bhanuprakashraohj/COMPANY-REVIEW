from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class CompanyReviewBase(BaseModel):
    company_name: str = Field(..., max_length=255)
    reviewer_name: Optional[str] = Field(None, max_length=255)
    rating: float = Field(..., ge=0, le=5)
    title: Optional[str] = Field(None, max_length=255)
    comment: Optional[str] = None


class CompanyReviewCreate(CompanyReviewBase):
    pass


class CompanyReviewRead(CompanyReviewBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class CompanyReviewUpdate(BaseModel):
    company_name: Optional[str] = Field(None, max_length=255)
    reviewer_name: Optional[str] = Field(None, max_length=255)
    rating: Optional[float] = Field(None, ge=0, le=5)
    title: Optional[str] = Field(None, max_length=255)
    comment: Optional[str] = None
