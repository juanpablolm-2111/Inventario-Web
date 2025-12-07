from typing import List
#Para indicar response_model=List[Producto] (GET /productos).
from fastapi import FastAPI, Depends, HTTPException, status
#Importamos componentes de FastAPI. Depends inyecta dependencias (aquí la sesión DB). HTTPException permite lanzar errores con códigos HTTP.
from sqlalchemy.orm import Session
#Tipo para anotar la sesión SQLAlchemy.
from fastapi.middleware.cors import CORSMiddleware

# Importes propios
from database import SessionLocal, engine, Base
#SessionLocal, engine, Base vienen de database.py (fábrica de sesiones, motor y clase base).
from models import Producto, ProductoIn, ProductoUpdate, ProductoDB
#Producto, ProductoIn, ProductoUpdate, ProductoDB vienen de models.py (Pydantic y SQLAlchemy).

# Crear tablas (si no existen) generando inventario.db con la tabla de productos
Base.metadata.create_all(bind=engine)

app = FastAPI() #Inicializa la app

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # Para desarrollo: permite peticiones desde cualquier origen
    allow_credentials=True,
    allow_methods=["*"],        # Permite GET/POST/PUT/DELETE/OPTIONS
    allow_headers=["*"],
)
#Los navegadores bloquean peticiones cross-origin por seguridad. Tu frontend hará peticiones desde file:/// o http://localhost, y sin CORS el navegador las rechazará.
#allow_origins=["*"] es para desarrollo solamente. En producción debes restringir al dominio de tu web.

# -----------------------
# Dependencia: sesión DB
# -----------------------
def get_db(): #get_db es un generador que abre una sesion y la cierra al terminar la peticion
    """
    Generador de sesión para inyectar en los endpoints.
    Siempre yield la sesión y la cierra después del request.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# -----------------------
# ENDPOINTS CRUD
# -----------------------

@app.get("/", tags=["salud"]) #Igual que antes, endpoint simple para comprobar servicio. tags ordena la doc en Swagger.
def inicio():
    return {"mensaje": "API de Inventario funcionando"}

# CREATE
@app.post("/productos", response_model=Producto, status_code=status.HTTP_201_CREATED, tags=["productos"])
#response_model=Producto — FastAPI serializa la salida con el modelo Pydantic que tiene orm_mode = True, lo que permite devolver la instancia ORM directamente.
def crear_producto(producto_in: ProductoIn, db: Session = Depends(get_db)):
    #producto_in: ProductoIn valida la entrada (sin id).
    """
    Crea un producto nuevo en la base de datos.
    El ID lo genera la DB automáticamente (AUTO INCREMENT).
    """
    nuevo = ProductoDB(nombre=producto_in.nombre, cantidad=producto_in.cantidad)
    #Creamos instancia ProductoDB y db.add(nuevo) la marca para insertar.
    db.add(nuevo)
    #db.commit() aplica la transacción (inserta en la Base de Datos).
    db.commit()
    db.refresh(nuevo)  # Trae los datos actualizados (incluido el id)
    #db.refresh(nuevo) recarga la instancia con datos de la Base de datos (por ejemplo el id autogenerado).
    return nuevo

# READ ALL
@app.get("/productos", response_model=List[Producto], tags=["productos"])
def obtener_productos(db: Session = Depends(get_db)):
    """
    Devuelve todos los productos de la tabla 'productos'.
    """
    productos = db.query(ProductoDB).all()
    #db.query(ProductoDB).all() obtiene todos los registros.
    return productos
    #Se devuelve la lista; FastAPI la serializa según List[Producto].

# READ ONE
@app.get("/productos/{id}", response_model=Producto, tags=["productos"])
def obtener_producto(id: int, db: Session = Depends(get_db)):
    """
    Devuelve un solo producto por su id.
    Lanza 404 si no existe.
    """
    producto = db.query(ProductoDB).filter(ProductoDB.id == id).first()
    #filter(...).first() devuelve la primera coincidencia o None.

    #Si no hay, lanzamos HTTPException(404) — esto devuelve un payload JSON con detail y status 404.
    if not producto:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")
    return producto

# UPDATE
@app.put("/productos/{id}", response_model=Producto, tags=["productos"])
def actualizar_producto(id: int, datos: ProductoUpdate, db: Session = Depends(get_db)):
    """
    Actualiza nombre y cantidad de un producto por id.
    No permite cambiar el ID.
    """
    producto_db = db.query(ProductoDB).filter(ProductoDB.id == id).first()
    #Buscamos registro, si no existe → 404.
    if not producto_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")

    #Actualizar campos permitidos
    producto_db.nombre = datos.nombre
    producto_db.cantidad = datos.cantidad
    #Actualizamos solo nombre y cantidad (ID se mantiene).

    db.add(producto_db)
    db.commit()
    #db.commit() guarda cambios
    db.refresh(producto_db)
    #db.refresh() trae versión actualizada.
    return producto_db

# DELETE
@app.delete("/productos/{id}", response_model=Producto, tags=["productos"])
#response_model=Producto formatea la salida como Pydantic; aquí devolvemos un dict con la misma forma.
def eliminar_producto(id: int, db: Session = Depends(get_db)):
    """
    Elimina un producto por id y devuelve el registro eliminado.
    """
    producto_db = db.query(ProductoDB).filter(ProductoDB.id == id).first()
    #Buscamos y borramos si no existe -> 404
    if not producto_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")

    # Guardamos una copia para devolverla luego de borrar
    eliminado = {
        "id": producto_db.id,
        "nombre": producto_db.nombre,
        "cantidad": producto_db.cantidad
    }

    db.delete(producto_db)
    db.commit()
    return eliminado
    #Devolvemos una copia (eliminado) para que el cliente vea qué se borró.