from fastapi import APIRouter
from app.api.api_v1.endpoints import users, hostels, auth, reviews

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(hostels.router, prefix="/hostels", tags=["hostels"])
api_router.include_router(reviews.router, prefix="", tags=["reviews"])
