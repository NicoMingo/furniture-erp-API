from pydantic import BaseModel, EmailStr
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
    created_at: datetime
    model_config = {"from_attributes": True}



# 1. Users (empleados/usuarios del sistema)

# id
# email
# password (hashed)
# full_name
# role (admin, fabricante, vendedor)
# created_at

# 2. Projects (proyectos/pedidos de clientes)

# id
# client_name
# client_email
# client_phone
# description (qué mueble quiere)
# wood_type (tipo de madera: roble, pino, etc)
# dimensions (medidas)
# estimated_hours (horas estimadas fabricación)
# material_cost (costo materiales)
# labor_cost (costo mano de obra)
# total_price (precio total al cliente)
# status (pendiente, en_progreso, completado, cancelado)
# user_id (FK → quién creó el proyecto)
# created_at
# updated_at

# 3. Materials (inventario de materiales)

# id
# name (nombre material: "Madera roble", "Tornillos", etc)
# type (madera, metal, herrajes, etc)
# quantity (cantidad disponible)
# unit (metros, kilos, unidades)
# cost_per_unit (costo por unidad)
# supplier (proveedor)
# created_at
# updated_at