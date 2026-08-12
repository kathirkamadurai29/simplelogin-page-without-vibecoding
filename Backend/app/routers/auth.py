from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.schemas.auth import LoginRequest
from app.services.auth_service import login_user

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post("/login")
def login(
    data: LoginRequest,
    db: Session = Depends(get_db),
):
    user = login_user(
        db=db,
        email=data.email,
        password=data.password,
    )
    if user is None:
        return{
            "success" : False,
            "message" : "Invaild email or password"
        }
    return{
        "success" : True,
        "message" : "Login successful",
        "user" : {
            "id" : user.id,
            "email" : user.email
        }
    }
