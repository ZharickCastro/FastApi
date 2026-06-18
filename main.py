from contextlib import asynccontextmanager

from fastapi import FastAPI

from config.database import Base, engine

from controllers.auth_controller import router as auth_router
from controllers.task_controller import router as task_router
from controllers.user_controller import router as user_router  


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Mi Backend Project",
    description="Proyecto educativo - Arquitectura en Capas",
    version="0.1.0",
    lifespan=lifespan,
)


app.include_router(auth_router)
app.include_router(task_router)
app.include_router(user_router)  # 2. Lo incluimos en la aplicación


@app.get("/")
async def bienvenida():
    return {"mensaje": "¡Bienvenido a Mi Backend Project!"}