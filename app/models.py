from sqlalchemy import Column, String, Integer, Boolean, Float, TIMESTAMP, text, Time, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key = True, nullable = False)
    email = Column(String, nullable = False, unique = True)
    password = Column(String, nullable = False)
    full_name = Column(String, nullable = False)
    role = Column(String, nullable = False)
    created_at = Column(TIMESTAMP(timezone = True), nullable = False, server_default = text("now()"))

class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key = True, nullable = False)
    client_name = Column(String, nullable = False)
    client_email = Column(String, nullable = False)
    client_phone = Column(String, nullable = False)
    description = Column(String, nullable = False)
    wood_type = Column(String, nullable = False)
    dimensions = Column(String, nullable = False)
    estimated_hours = Column(Integer, nullable = False)
    material_cost = Column(Float, nullable = False)
    labor_cost = Column(Float, nullable = False)
    total_price = Column(Float, nullable = False)
    status = Column(String, nullable = False)
    user_who_took_order = relationship("User")
    user_who_took_order_id = Column(Integer, ForeignKey("users.id", ondelete = "SET NULL"), nullable = True)
    created_at = Column(TIMESTAMP(timezone = True), nullable = False, server_default = text("now()"))
    updated_at = Column(TIMESTAMP(timezone = True), nullable = False, server_default = text("now()"), onupdate = text("now()"))

class Material(Base):
    __tablename__ = "materials"

    id = Column(Integer, primary_key = True, nullable = False)
    name = Column(String, nullable = False, unique = True)
    type = Column(String, nullable = False)
    quantity = Column(Float, nullable = False)
    unit = Column(String, nullable = False)
    cost_per_unit = Column(Float, nullable = False)
    supplier = Column(String, nullable = False)
    created_at = Column(TIMESTAMP(timezone = True), nullable = False, server_default = text("now()"))
    updated_at = Column(TIMESTAMP(timezone = True), nullable = False, server_default = text("now()"), onupdate = text("now()"))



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
