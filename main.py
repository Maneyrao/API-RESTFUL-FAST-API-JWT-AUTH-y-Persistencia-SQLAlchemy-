from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import users
from auth import login
from database.connection import engine
from database.connection import Base

app = FastAPI(
    title="THIAGO'S API REST",description="API modular con autenticación JWT y SQLAlchemy",
    version="1.1.0")

#Crea las tablas en la base de datos
Base.metadata.create_all(bind=engine)

#Configuración CORS
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "https://tu-frontend.vercel.app"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
    )

# Routers
app.include_router(users.router)
app.include_router(login.router)
