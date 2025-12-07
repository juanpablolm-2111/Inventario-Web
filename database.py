from sqlalchemy import create_engine
# create_engine crea la conexion con la base de datos
from sqlalchemy.orm import sessionmaker, declarative_base
# sessionmaker crea sesiones (Conexiones temporales)
# declarative_base permite definir modelos de base de datos (tablas)

DATABASEURL = "sqlite:///inventario.db"
# URL de la base de datos. SQLite crea el archivo inventario.db en la carpeta del proyecto

engine = create_engine(DATABASEURL,connect_args={"check_same_thread":False})
# engine es la conexion principal con la base de datos
# connect_args es obligatorio en SQLite para permitir varias conexiones a la vez

SessionLocal = sessionmaker(autocommit = False, autoflush = False, bind = engine)
# Sessionlocal sera una fabrica de sesiones para ejecutar consultas

Base = declarative_base()
# Base sera la clase base desde donde definiremos nuestras tablas
