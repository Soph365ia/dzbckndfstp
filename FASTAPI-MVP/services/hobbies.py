from schemas import Hobby, HobbyCreate, HobbyUpdate
from datetime import datetime
from typing import List, Optional

hobby_db = []
next_id = 1

class HobbyService:
    def create_hobby(self, hobby: HobbyCreate) -> Hobby:
        global next_id
        new_hobby = Hobby(
            id=next_id,
            name=hobby.name,
            category=hobby.category,
            description=hobby.description,
            created_at=datetime.now()
        )
        hobby_db.append(new_hobby)
        next_id += 1
        return new_hobby

    def get_all_hobbies(self) -> List[Hobby]:
        return hobby_db

    def get_hobby_by_id(self, hobby_id: int) -> Optional[Hobby]:
        for h in hobby_db:
            if h.id == hobby_id:
                return h
        return None

    def update_hobby(self, hobby_id: int, hobby: HobbyUpdate) -> Optional[Hobby]:
        for i, h in enumerate(hobby_db):
            if h.id == hobby_id:
                updated = Hobby(
                    id=hobby_id,
                    name=hobby.name,
                    category=hobby.category,
                    description=hobby.description,
                    created_at=h.created_at
                )
                hobby_db[i] = updated
                return updated
        return None

    def delete_hobby(self, hobby_id: int) -> bool:
        for i, h in enumerate(hobby_db):
            if h.id == hobby_id:
                del hobby_db[i]
                return True
        return False
