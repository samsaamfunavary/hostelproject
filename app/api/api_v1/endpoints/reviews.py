from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps
from app.db.database import get_db

router = APIRouter()

@router.get("/hostels/{hostel_id}/reviews", response_model=List[schemas.Review])
def read_reviews(
    *,
    db: Session = Depends(get_db),
    hostel_id: int,
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    📝 **Get reviews for a specific hostel**
    
    Retrieve all reviews for a hostel. This is a public endpoint.
    """
    # Verify hostel exists
    hostel = crud.hostel.get(db, id=hostel_id)
    if not hostel:
        raise HTTPException(status_code=404, detail="Hostel not found")
    
    reviews = crud.review.get_multi_by_hostel(db, hostel_id=hostel_id, skip=skip, limit=limit)
    return reviews

@router.post("/hostels/{hostel_id}/reviews", response_model=schemas.Review)
def create_review(
    *,
    db: Session = Depends(get_db),
    hostel_id: int,
    review_in: schemas.ReviewCreate,
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    ⭐ **Create a review for a hostel**
    
    **Permissions:**
    - **All authenticated users** can create reviews
    
    **Usage:**
    - Provide rating (1-5) and optional comment
    - One review per user per hostel
    """
    # Verify hostel exists
    hostel = crud.hostel.get(db, id=hostel_id)
    if not hostel:
        raise HTTPException(status_code=404, detail="Hostel not found")
    
    # Check if user already reviewed this hostel
    existing_review = db.query(models.Review).filter(
        models.Review.hostel_id == hostel_id,
        models.Review.user_id == current_user.id
    ).first()
    
    if existing_review:
        raise HTTPException(
            status_code=400, 
            detail="You have already reviewed this hostel"
        )
    
    # Create review instance directly
    review = models.Review(
        hostel_id=hostel_id,
        user_id=current_user.id,
        rating=review_in.rating,
        comment=review_in.comment
    )
    
    db.add(review)
    db.commit()
    db.refresh(review)
    
    return review

@router.get("/users/{user_id}/reviews", response_model=List[schemas.Review])
def read_user_reviews(
    *,
    db: Session = Depends(get_db),
    user_id: int,
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    📝 **Get reviews by a specific user**
    
    **Permissions:**
    - Users can view their own reviews
    - Admins can view any user's reviews
    """
    # Check permissions
    if user_id != current_user.id and not crud.user.is_admin(current_user):
        raise HTTPException(
            status_code=403, 
            detail="Not enough permissions to view this user's reviews"
        )
    
    reviews = crud.review.get_multi_by_user(db, user_id=user_id, skip=skip, limit=limit)
    return reviews

@router.put("/reviews/{review_id}", response_model=schemas.Review)
def update_review(
    *,
    db: Session = Depends(get_db),
    review_id: int,
    review_in: schemas.ReviewUpdate,
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    ✏️ **Update a review**
    
    **Permissions:**
    - Users can update their own reviews
    - Admins can update any review
    """
    review = crud.review.get(db, id=review_id)
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    
    # Check permissions
    if review.user_id != current_user.id and not crud.user.is_admin(current_user):
        raise HTTPException(
            status_code=403, 
            detail="Not enough permissions to update this review"
        )
    
    review = crud.review.update(db, db_obj=review, obj_in=review_in)
    return review

@router.delete("/reviews/{review_id}", response_model=schemas.Review)
def delete_review(
    *,
    db: Session = Depends(get_db),
    review_id: int,
    current_user: models.User = Depends(deps.get_current_user),
) -> Any:
    """
    🗑️ **Delete a review**
    
    **Permissions:**
    - Users can delete their own reviews
    - Admins can delete any review
    """
    review = crud.review.get(db, id=review_id)
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    
    # Check permissions
    if review.user_id != current_user.id and not crud.user.is_admin(current_user):
        raise HTTPException(
            status_code=403, 
            detail="Not enough permissions to delete this review"
        )
    
    review = crud.review.remove(db, id=review_id)
    return review
