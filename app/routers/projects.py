import uuid
from fastapi import APIRouter, status, HTTPException, Depends, Response
from typing import List, Optional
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

@router.get("/", response_model = List[schemas.ProjectOut])
def list_projects(db: Session = Depends(get_db), current_user: models.User = Depends(oauth2.get_current_user),  limit: int = 10, skip: int = 0, search: Optional[str] = "", status: Optional[str] = None, client_name: Optional[str] = None):

    projects_query = db.query(models.Project)

    if search:
        projects_query = projects_query.filter(models.Project.description.contains(search))
    
    if status:
        projects_query = projects_query.filter(models.Project.status == status)
    
    if client_name:
        projects_query = projects_query.filter(models.Project.client_name.contains(client_name))

    projects_list = projects_query.limit(limit).offset(skip).all()

    return projects_list

@router.get("/{id}", response_model = schemas.ProjectOut)
def get_specific_project(id: int, db: Session = Depends(get_db), current_user: models.User = Depends(oauth2.get_current_user)):

    project = db.query(models.Project).filter(models.Project.id == id).first()

    if project is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "The project with the requested ID doesn't exist")

    return project

@router.put("/{id}", response_model = schemas.ProjectOut)
def update_project(id: int, update_request: schemas.ProjectCreate, db: Session = Depends(get_db), current_user: models.User = Depends(oauth2.get_current_user)):

    project_query = db.query(models.Project).filter(models.Project.id == id)

    project_to_update = project_query.first()

    if project_to_update is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "The project with the requested ID doesn't exist")

    if project_to_update.user_who_took_order_id != current_user.id:
        raise HTTPException(status_code = status.HTTP_403_FORBIDDEN, detail = "You are not allowed to perform this action.")
    
    project_query.update(update_request.model_dump())
    db.commit()

    return project_query.first()

@router.delete("/{id}", status_code = status.HTTP_204_NO_CONTENT)
def delete_project(id: int, db: Session = Depends(get_db), current_user: models.User = Depends(oauth2.get_current_user)):
    project_query = db.query(models.Project).filter(models.Project.id == id)

    project_to_delete = project_query.first()

    if project_to_delete is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "The project with the requested ID doesn't exist")

    if project_to_delete.user_who_took_order_id != current_user.id:
        raise HTTPException(status_code = status.HTTP_403_FORBIDDEN, detail = "You are not allowed to perform this action.")
    
    project_query.delete(synchronize_session = False)
    db.commit()

    return Response(status_code = status.HTTP_204_NO_CONTENT)
