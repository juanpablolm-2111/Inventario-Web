from pydantic import BaseModel 
#BaseModel es la clase principal de pydantic y permite crear modelos de datos que FastAPI entiende y valida
from sqlalchemy import Column, Integer, String
#Importaciones para definir las columnas en las tablas
from database import Base
#Importar Base del archivo database.py permite que SQLAlchemy genere la tabla
class ProductoIn(BaseModel): 
#Creamos una clase llamada ProductoIn que representara a los productos del inventario ingresados por el cliente
#El cliente solo ingresa nombre y cantidad ya que el id es mas bien de backend
    nombre: str #El producto debe tener un atributo que haga referencia al nombre del producto y que sea string
    cantidad: int #El producto debe tener un atributo que haga referencia a la cantidad en inventario y que sea entero
class Producto(BaseModel):
    id: int #El producto debe tener un atributo que haga referencia a su id y que sea entero
    nombre: str
    cantidad: int
    class Config:
        orm_mode = True
        # Permite convertir objetos SQLAlchemy -> JSON automáticamente
class ProductoUpdate(BaseModel): 
#Clase llamada ProductoUpdate que se llamara cuando se desee actualizar un elemento de la lista sin cambiar su ID
    nombre: str
    cantidad: int
#FastAPI se encargara de revisar que el usuario envie tipos de datos validos
class ProductoDB(Base):
    __tablename__ = "productos"
    #Este sera el nombre de la tabla en la base de datos
    id = Column(Integer, primary_key = True, index = True)
    # primary_key=True define que la columna es la clave principal
    # index=True acelera las búsquedas por ID
    nombre = Column(String, nullable = False)
    # Nombre obligatorio, no puede ser nulo
    cantidad = Column(Integer, nullable = False)
    # Cantidad obligatoria
