
#Herramientas de sqlalchemy
from sqlalchemy import create_engine, MetaData
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base



#crea un archivo local 
DATABASE_URL = "sqlite:///./users.db"

#El "engine" es la conexión entre tu código Python y la base de datos

#SQLAlchemy lo usa para ejecutar comandos de sql
#El parámetro "check_same_thread=False" es necesario solo para SQLite,
#ya que por defecto no permite que varios hilos accedan a la misma conexión.
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)

# Las "sesiones" son conexiones temporales con la base de datos.
# Se crean para ejecutar consultas y se cierran cuando terminás.
# autocommit=False: los cambios no se guardan hasta que hagas db.commit()
# autoflush=False → evita sincronizaciones automáticas 
# bind=engine  vincula la sesión con el motor que acabamos de crear
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# "MetaData" almacena información sobre todas las tablas y columnas definidas.
metadata = MetaData()
Base = declarative_base() 
#Es la clase de la que heredan tus modelos (User, etc.). Sin esto, Base.metadata.create_all() no sabe qué crear.



def init_db():
    from models import db_models  # importa los modelos para registrarlos
    Base.metadata.create_all(bind=engine)
    
#Dependencia para usar en Depends
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
