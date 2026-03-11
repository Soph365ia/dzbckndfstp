from fastapi import APIRouter
from api.hobbies import router as hobbies_router
common_router = APIRouter()
common_router.include_router(hobbies_router)
