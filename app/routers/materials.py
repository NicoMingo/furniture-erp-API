from fastapi import APIRouter, HTTPException, status, Depends, Response
from sqlalchemy.orm import Session
from typing import List, Optional
from ..database import get_db
from .. import schemas, models, oauth2

router = APIRouter(
    prefix = "/materials",
    tags = ["Materials"]
)

@router.post("/", status_code = status.HTTP_201_CREATED, response_model = schemas.MaterialOut)
def add_material(material: schemas.MaterialCreate, current_user: models.User = Depends(oauth2.get_current_user), db: Session = Depends(get_db)):

    search_material = db.query(models.Material).filter(models.Material.name == material.name).first()

    if search_material is not None:
        raise HTTPException(status_code = status.HTTP_409_CONFLICT, detail = "This material is already in the database.")
    
    new_material = models.Material(owner_id = current_user.id, **material.model_dump())

    db.add(new_material)
    db.commit()
    db.refresh(new_material)

    return new_material

@router.get("/", response_model = List[schemas.MaterialOut])
def list_materials(db: Session = Depends(get_db), current_user: models.User = Depends(oauth2.get_current_user), limit: int = 10, skip: int = 0, name: Optional[str] = None):

    materials_query = db.query(models.Material)

    if name:
        materials_query = materials_query.filter(models.Material.name.contains(name))

    list_materials = materials_query.limit(limit).offset(skip).all()

    return list_materials

@router.get("/{id}", response_model = schemas.MaterialOut)
def get_specific_material(id: int, db: Session = Depends(get_db), current_user: models.User = Depends(oauth2.get_current_user)):

    material = db.query(models.Material).filter(models.Material.id == id).first()

    if material is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "The requested material was not found")
    
    return material

@router.put("/{id}", response_model = schemas.MaterialOut)
def update_material(id: int, material: schemas.MaterialCreate, db: Session = Depends(get_db), current_user: models.User = Depends(oauth2.get_current_user)):

    search_material = db.query(models.Material).filter(models.Material.id == id)

    material_to_update = search_material.first()

    if material_to_update is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "The requested material was not found")
    
    if current_user.id != material_to_update.owner_id:
        raise HTTPException(status_code = status.HTTP_401_UNAUTHORIZED, detail = "You are unauthorized to perform this action")
    
    search_material.update(material.model_dump(), synchronize_session = False)

    db.commit()

    return search_material.first()

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_material(id: int, db: Session = Depends(get_db), current_user: models.User = Depends(oauth2.get_current_user)):

    material_query = db.query(models.Material).filter(models.Material.id == id)

    material_to_delete = material_query.first()

    if material_to_delete is None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "The requested material was not found")
    
    if current_user.id != material_to_delete.owner_id:
        raise HTTPException(status_code = status.HTTP_401_UNAUTHORIZED, detail = "You are unauthorized to perform this action")
    
    material_query.delete(synchronize_session = False)
    db.commit()
    return Response(status_code = status.HTTP_204_NO_CONTENT)