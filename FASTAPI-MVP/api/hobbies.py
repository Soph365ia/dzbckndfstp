from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import JSONResponse
from schemas import Hobby, HobbyCreate, HobbyUpdate
from services import HobbyService
from typing import List

router = APIRouter(prefix="/hobbies", tags=["Hobbies"])

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_hobby(hobby: HobbyCreate, service: HobbyService = Depends()):
    return {"message": "Hobby created", "hobby": service.create_hobby(hobby).model_dump()}

@router.get("/", response_model=List[Hobby])
def get_hobbies(service: HobbyService = Depends()):
    return service.get_all_hobbies()

@router.get("/{hobby_id}", response_model=Hobby)
def get_hobby(hobby_id: int, service: HobbyService = Depends()):
    hobby = service.get_hobby_by_id(hobby_id)
    if not hobby:
        raise HTTPException(status_code=404, detail="Hobby not found")
    return hobby

@router.patch("/{hobby_id}", response_model=Hobby)
def update_hobby(hobby_id: int, hobby: HobbyUpdate, service: HobbyService = Depends()):
    updated = service.update_hobby(hobby_id, hobby)
    if not updated:
        raise HTTPException(status_code=404, detail="Hobby not found")
    return updated

@router.delete("/{hobby_id}", status_code=status.HTTP_200_OK)
def delete_hobby(hobby_id: int, service: HobbyService = Depends()):
    if not service.delete_hobby(hobby_id):
        raise HTTPException(status_code=404, detail="Hobby not found")
    return {"message": "Hobby deleted"}
