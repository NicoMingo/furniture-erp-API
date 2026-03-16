from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from .. import schemas, oauth2, models, utils

router = APIRouter(
    prefix = "/auth",
    tags = ["Auth"]
)

@router.post("/signup", response_model = schemas.UserOut, status_code = status.HTTP_201_CREATED)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):

    search_user = db.query(models.User).filter(models.User.email == user.email).first()

    # Here we check if the email provided is already being used.
    if search_user is not None:
        raise HTTPException(status_code = status.HTTP_409_CONFLICT, detail = "The email address provided is already associated with an existing account.")
    
    hashed_password = utils.hash(user.password)
    
    user_dict = user.model_dump()
    user_dict.update({"password": hashed_password})

    new_user = models.User(**user_dict)
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user