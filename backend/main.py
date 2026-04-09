from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from . import crud, models, schemas
from .db import Base, engine, get_db


# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Company Reviews API", 
    version="1.0.0",
    description="A comprehensive API for managing company reviews",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173", 
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    """API root endpoint with basic information"""
    return {
        "message": "Company Reviews API", 
        "version": "1.0.0", 
        "docs": "/docs",
        "endpoints": {
            "health": "/health",
            "reviews": "/reviews",
            "companies": "/companies",
            "stats": "/stats"
        }
    }


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "company-reviews-api"}


@app.get("/reviews", response_model=list[schemas.CompanyReviewRead])
def get_reviews(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    """Get all company reviews with pagination (default 10 reviews)"""
    return crud.get_reviews(db, skip=skip, limit=limit)


@app.get("/reviews/{review_id}", response_model=schemas.CompanyReviewRead)
def get_review(review_id: int, db: Session = Depends(get_db)):
    """Get a specific review by ID"""
    review = crud.get_review_by_id(db, review_id=review_id)
    if review is None:
        raise HTTPException(status_code=404, detail="Review not found")
    return review


@app.post("/reviews", response_model=schemas.CompanyReviewRead, status_code=201)
def create_review(review: schemas.CompanyReviewCreate, db: Session = Depends(get_db)):
    """Create a new company review"""
    return crud.create_review(db, review)


@app.put("/reviews/{review_id}", response_model=schemas.CompanyReviewRead)
def update_review(review_id: int, review: schemas.CompanyReviewUpdate, db: Session = Depends(get_db)):
    """Update an existing review"""
    updated_review = crud.update_review(db, review_id, review)
    if updated_review is None:
        raise HTTPException(status_code=404, detail="Review not found")
    return updated_review


@app.delete("/reviews/{review_id}")
def delete_review(review_id: int, db: Session = Depends(get_db)):
    """Delete a review by ID"""
    success = crud.delete_review(db, review_id=review_id)
    if not success:
        raise HTTPException(status_code=404, detail="Review not found")
    return {"message": "Review deleted successfully"}


@app.get("/companies", response_model=list[str])
def get_companies(limit: int = 10, db: Session = Depends(get_db)):
    """Get list of companies that have reviews (default 10 companies)"""
    return crud.get_all_companies(db, limit=limit)


@app.get("/companies/{company_name}/reviews", response_model=list[schemas.CompanyReviewRead])
def get_company_reviews(company_name: str, db: Session = Depends(get_db)):
    """Get all reviews for a specific company"""
    return crud.get_reviews_by_company(db, company_name=company_name)


@app.get("/stats")
def get_review_stats(db: Session = Depends(get_db)):
    """Get review statistics"""
    return crud.get_review_stats(db)


@app.get("/search")
def search_reviews(q: str, skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    """Search reviews by company name, title, or comment (default 10 results)"""
    return crud.search_reviews(db, q, skip=skip, limit=limit)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
