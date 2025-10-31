from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
from models.user_models import UserCreate, UserRead, UserBase
from models.db_models import User as DBUser
from auth.login import crypt

from database.connection import get_db
from auth.jwt_auth_users import current_user

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/me", response_model=UserRead)
async def get_my_profile(user = Depends(current_user)):
    return user

@router.get("/usersjson")
async def usersjson():  
    return [{"name": "thiago", "surname": "maneyro", "url": "https://moure.dev", "age": ""},
            {"name": "Aylen", "surname": "Perez", "url": "https://moure.dev2","age": "21"},
            {"name": "Jacqueline", "surname": "Di Criscenzo", "url": "https://moure.dev2","age": "19"}]

@router.get("/", response_model=list[UserRead])
async def get_users(
    db: Session = Depends(get_db),
    user: DBUser = Depends(current_user)):  
    
    users = db.query(DBUser).all()
    return users






#query con ID, y base de datos 
@router.get("/user/{id}", response_model=UserRead)
async def get_user(id: int, db: Session = Depends(get_db)):
    user = db.query(DBUser).filter(DBUser.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return user
 
 


@router.post("/", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def create_user(new_user: UserCreate, db: Session = Depends(get_db)):

    existing_user = db.query(DBUser).filter(
        (DBUser.email == new_user.email) | (DBUser.username == new_user.username)
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Ese mail o usuario ya se encuentra registrado."
        )

    user = DBUser(
    username=new_user.username,
    email=new_user.email,
    password=crypt.hash(new_user.password)   # ← ESTA ES LA CORRECCIÓN
)
    
    
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
    
                        
@router.put("/{id}", response_model=UserRead)
async def update_user(
    id: int,
    updated_user: UserBase,  #modelo con los campos que se pueden actualizar
    db: Session = Depends(get_db)):
  
    user = db.query(DBUser).filter(DBUser.id == id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,detail="Usuario no encontrado")

    for key, value in updated_user.dict().items():
        setattr(user, key, value)  
    db.commit()
    db.refresh(user)
    return user


@router.delete("/{id}", status_code=status.HTTP_200_OK)
async def delete_user(id: int, db: Session = Depends(get_db)):
    #esto es la manera de verificar si existe algo, estandar, obvio.
    user = db.query(DBUser).filter(DBUser.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")

    db.delete(user)
    db.commit()
    return {"detail": "Usuario eliminado"}