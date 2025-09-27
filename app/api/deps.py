from typing import Generator
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt
from pydantic import ValidationError
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.core import security
from app.core.config import settings
from app.db.database import get_db
from app.models.user import UserRole

reusable_oauth2 = OAuth2PasswordBearer(
    tokenUrl=f"{settings.API_V1_STR}/auth/login"
)

def get_current_user(
    db: Session = Depends(get_db),
    token: str = Depends(reusable_oauth2)
) -> models.User:
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM]
        )
        token_data = schemas.TokenPayload(**payload)
    except (jwt.JWTError, ValidationError):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Could not validate credentials",
        )
    user = crud.user.get(db, id=token_data.sub)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

def get_current_admin(
    current_user: models.User = Depends(get_current_user),
) -> models.User:
    if not crud.user.is_admin(current_user):
        raise HTTPException(
            status_code=400, detail="The user doesn't have admin privileges"
        )
    return current_user

def get_current_owner(
    current_user: models.User = Depends(get_current_user),
) -> models.User:
    if not crud.user.is_owner(current_user):
        raise HTTPException(
            status_code=400, detail="The user doesn't have owner privileges"
        )
    return current_user

def get_current_student(
    current_user: models.User = Depends(get_current_user),
) -> models.User:
    if not crud.user.is_student(current_user):
        raise HTTPException(
            status_code=400, detail="The user doesn't have student privileges"
        )
    return current_user

def get_current_owner_or_admin(
    current_user: models.User = Depends(get_current_user),
) -> models.User:
    if not (crud.user.is_owner(current_user) or crud.user.is_admin(current_user)):
        raise HTTPException(
            status_code=400, detail="The user doesn't have owner or admin privileges"
        )
    return current_user
