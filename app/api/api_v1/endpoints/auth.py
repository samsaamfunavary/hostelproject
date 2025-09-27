from datetime import timedelta
from typing import Any
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps
from app.core import security
from app.core.config import settings
from app.db.database import get_db

router = APIRouter()

@router.post("/login", response_model=schemas.Token)
def login_for_access_token(
    db: Session = Depends(get_db), form_data: OAuth2PasswordRequestForm = Depends()
) -> Any:
    """
    🔐 **Login to get access token**
    
    Use this endpoint to authenticate and get a JWT token for accessing protected endpoints.
    
    **Demo Accounts:**
    - **Admin**: `admin@hostelfinder.com` / `admin123`
    - **Owner**: `owner@hostelfinder.com` / `owner123`  
    - **Student**: `student@hostelfinder.com` / `student123`
    
    **Usage:**
    1. Enter email as username
    2. Enter password
    3. Copy the returned `access_token`
    4. Click "Authorize" button in Swagger UI
    5. Paste the token (without "Bearer " prefix)
    """
    user = crud.user.authenticate(
        db, email=form_data.username, password=form_data.password
    )
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return {
        "access_token": security.create_access_token(
            user.id, expires_delta=access_token_expires
        ),
        "token_type": "bearer",
    }

@router.post("/register", response_model=schemas.User)
def register_user(
    *,
    db: Session = Depends(get_db),
    user_in: schemas.UserCreate,
) -> Any:
    """
    📝 **Register new user**
    
    Create a new user account. After registration, use the login endpoint to get an access token.
    
    **User Roles:**
    - `student`: Can view hostels, create reviews, add favorites
    - `owner`: Can create and manage hostels and rooms
    - `admin`: Full system access
    """
    user = crud.user.get_by_email(db, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this email already exists in the system.",
        )
    user = crud.user.create(db, obj_in=user_in)
    return user
