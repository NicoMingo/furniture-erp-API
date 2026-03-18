from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: str
    role: str

class UserOut(BaseModel):
    id: int
    email: EmailStr
    full_name: str
    role: str
    created_at: datetime
    model_config = {"from_attributes": True}

class ProjectCreate(BaseModel):
    client_name: str
    client_email: EmailStr
    client_phone: str
    description: str
    wood_type: str
    dimensions: str
    estimated_hours: int
    material_cost: float
    labor_cost: float
    total_price: float
    status: str

class ProjectOut(ProjectCreate):
    id: int
    project_code: str
    user_who_took_order: UserOut
    user_who_took_order_id: int
    created_at: datetime
    model_config = {"from_attributes": True}

class MaterialsCreate(BaseModel):
    name: str
    type: str
    quantity: float
    unit: str
    cost_per_unit: float
    supplier: str

class MaterialsOut(MaterialsCreate):
    id: int
    owner: UserOut
    owner_id: int
    created_at: datetime
    model_config = {"from_attributes": True}

class TokenData(BaseModel):
    id: Optional[int] = None