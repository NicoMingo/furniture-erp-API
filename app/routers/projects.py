import uuid
from fastapi import APIRouter, status, HTTPException, Depends
from sqlalchemy.orm import Session
from .. import schemas, models, oauth2
from ..database import get_db

router = APIRouter(
    prefix = "/projects",
    tags = ["Projects"]
)

@router.post("/", status_code = status.HTTP_201_CREATED, response_model = schemas.ProjectOut)
def create_project(project: schemas.ProjectCreate, db: Session = Depends(get_db), current_user: models.User = Depends(oauth2.get_current_user)):

    # We need to convert it to str because uuid.uuid4() returns a UUID object, UUID objects are 128-bit integers, convert to hex string to get a 8-character short code
    project_code = f"COT-{uuid.uuid4().hex[:8].upper()}"

    new_project = models.Project(project_code = project_code, user_who_took_order_id = current_user.id, **project.model_dump())

    db.add(new_project)
    db.commit()
    db.refresh(new_project)

    return new_project