from fastapi import HTTPException, status, Depends
from sqlalchemy.orm import Session
from models.db_models import User as DBUser   # <-- cambio importante
from database.connection import get_db


def search_users(user_id: int, db: Session):
    """
    Busca un usuario en la base de datos por ID.
    Lanza excepción HTTP si no existe.
    """
    user = db.query(DBUser).filter(DBUser.id == user_id).first()  # <-- corregido
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Usuario con id {user_id} no encontrado."
        )
    return user
