from fastapi import FastAPI
from .routers import auth, materials, projects

app = FastAPI()

app.include_router(auth.router)
app.include_router(materials.router)
app.include_router(projects.router)

