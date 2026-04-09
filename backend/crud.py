from typing import List, Optional

from sqlalchemy import func, desc
from sqlalchemy.orm import Session

from . import models, schemas


def get_reviews(db: Session, skip: int = 0, limit: int = 100) -> List[models.CompanyReview]:
    """Get all reviews with pagination"""
    return db.query(models.CompanyReview).offset(skip).limit(limit).all()


def get_review_by_id(db: Session, review_id: int) -> Optional[models.CompanyReview]:
    """Get a specific review by ID"""
    return db.query(models.CompanyReview).filter(models.CompanyReview.id == review_id).first()


def get_reviews_by_company(db: Session, company_name: str) -> List[models.CompanyReview]:
    """Get all reviews for a specific company"""
    return db.query(models.CompanyReview).filter(
        models.CompanyReview.company_name == company_name
    ).order_by(desc(models.CompanyReview.created_at)).all()


def create_review(db: Session, review: schemas.CompanyReviewCreate) -> models.CompanyReview:
    """Create a new review"""
    db_review = models.CompanyReview(**review.dict())
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review


def update_review(db: Session, review_id: int, review: schemas.CompanyReviewUpdate) -> Optional[models.CompanyReview]:
    """Update an existing review"""
    db_review = get_review_by_id(db, review_id)
    if db_review:
        update_data = review.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_review, key, value)
        db.commit()
        db.refresh(db_review)
    return db_review


def delete_review(db: Session, review_id: int) -> bool:
    """Delete a review by ID"""
    db_review = get_review_by_id(db, review_id)
    if db_review:
        db.delete(db_review)
        db.commit()
        return True
    return False


def get_all_companies(db: Session, limit: int = 100) -> List[str]:
    """Get list of companies that have reviews (with optional limit)"""
    query = db.query(models.CompanyReview.company_name).distinct()
    if limit:
        query = query.limit(limit)
    result = query.all()
    return [row[0] for row in result]


def get_review_stats(db: Session) -> dict:
    """Get review statistics"""
    total_reviews = db.query(models.CompanyReview).count()
    avg_rating = db.query(func.avg(models.CompanyReview.rating)).scalar() or 0
    total_companies = len(get_all_companies(db))
    
    return {
        "total_reviews": total_reviews,
        "average_rating": round(avg_rating, 2),
        "total_companies": total_companies
    }


def search_reviews(db: Session, query: str, skip: int = 0, limit: int = 100) -> List[models.CompanyReview]:
    """Search reviews by company name or comment"""
    search_filter = (
        models.CompanyReview.company_name.contains(query) |
        models.CompanyReview.comment.contains(query) |
        models.CompanyReview.title.contains(query)
    )
    return db.query(models.CompanyReview).filter(search_filter).offset(skip).limit(limit).all()
