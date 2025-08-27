from fastapi import APIRouter, Depends
from ..schemas import UserOut
from ..models import User
from ..auth import get_current_user

router = APIRouter(tags=["me"])

@router.get("/me", response_model=UserOut)
def me(user: User = Depends(get_current_user)):
    return user
