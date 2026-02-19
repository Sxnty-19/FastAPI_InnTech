from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

#from routes.auth_routes import router as auth_router
from routes.usuario_routes import router as usuario_router

app = FastAPI(
    title="FastAPI InnTech",
    description="Backend desarrollado con FastAPI.",
    version="1.2.1"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#app.include_router(name_router, prefix="/name", tags=["Name"])
app.include_router(usuario_router, prefix="/usuarios", tags=["Usuarios"])