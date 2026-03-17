from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from typing import List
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

@router.post("/login", status_code = status.HTTP_202_ACCEPTED)
def login(user_credentials: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):

    # Remember the variable in which the email is stored is called "username" due to the OAuth2PasswordRequestForm
    search_user = db.query(models.User).filter(models.User.email == user_credentials.username).first()

    if search_user is None:
        raise HTTPException(status_code = status.HTTP_401_UNAUTHORIZED, detail = "Invalid Credentials")
    
    if utils.verify(user_credentials.password, search_user.password) is False:
        raise HTTPException(status_code = status.HTTP_401_UNAUTHORIZED, detail = "Invalid Credentials")
    
    jwt = oauth2.create_access_token({"user_id": search_user.id})

    return {"access_token": jwt, "token_type": "bearer"}

@router.get("/me", status_code = status.HTTP_200_OK, response_model = schemas.UserOut)
def show_user_information(current_user: schemas.UserOut = Depends(oauth2.get_current_user), db: Session = Depends(get_db)):

    return current_user