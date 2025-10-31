from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import jwt, JWTError
from passlib.context import CryptContext
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from models.db_models import User
from database.connection import get_db

router = APIRouter(prefix="/auth", tags=["Auth"])

ALGORITHM = "HS256"
#algoritmo de encriptación

oauth2 = OAuth2PasswordBearer(tokenUrl="/auth/login")
#Define el sistema de autenticación OAuth2, indicando que los tokens se obtienen desde el endpoint
#llamado"login"

crypt = CryptContext(schemes=["bcrypt"])
#encripta la contraseña


acces_token_duration = 10
#el token dura 10 minuto.
SECRET = "J3"
#es la clave secreta que se usa para firmar y verificar JWT.
#la puse por poner, puede ser cualquier cosa, se suele usar otro estandar de contraseña.



exception400= status.HTTP_400_BAD_REQUEST

@router.post("/login")
#estandar también para loguearte.
async def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
#async def login(form: OAuth2PasswordRequestForm = Depends()):
    user = db.query(User).filter(User.username == form.username).first()
    if not user:
        raise HTTPException(
           status_code = exception400,detail="el usuario no se ha encontrado" ) 
        
    
    #crypt.verify(form.password, user.password)
    #uso la contraseña original del formulario, y la encriptada
    
    
    
    if not crypt.verify(form.password, user.password):
        raise HTTPException(
            status_code = exception400, detail="la contraseña no coincide")
        
    #esto es standar dentro de la manera de 
    #pedir autentificaciones
    # el token debería ser algo encriptado
    acces_token_expiration = timedelta(minutes=acces_token_duration)
    
    
    #toma un minuto de expiración para el token
   ### expire = datetime.utcnow() + timedelta(minutes=acces_token_duration)
    #toma el tiempo del sistema + 1' para que expire.

    
    
    #token de acceso (JWT)

#"sub": el nombre del usuario autenticado
#"exp": fecha de expiración (en minutos desde el login)
#El token se firma con la clave SECRET usando el agoritmo que le pase de encript.
    acces_token = jwt.encode(
    {"sub": user.username, "exp": datetime.utcnow() + timedelta(minutes=acces_token_duration)},
    SECRET,
    algorithm=ALGORITHM
    )

    return {"access_token": acces_token, "token_type": "bearer"}

