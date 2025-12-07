# Inventario Web

Proyecto de inventario web desarrollado con **FastAPI**, **Python**, **JavaScript**, **HTML** y **CSS**.  
Permite **agregar, editar, eliminar y listar productos**, con validación de datos y actualización de tabla en tiempo real. Incluye persistencia de datos usando **SQLite**.

---

## 📌 Tecnologías utilizadas

- **Python 3.10**  
- **FastAPI** (API RESTful)  
- **Pydantic** (modelado y validación de datos)  
- **SQLite** (base de datos ligera)  
- **HTML5** (estructura del front-end)  
- **CSS3** (estilos y diseño responsivo)  
- **JavaScript** (interactividad y consumo de API)

---

## 📂 Estructura del proyecto

│── main.py # Archivo principal de FastAPI
│── models.py # Modelos Pydantic para validar datos
│── database.py # Conexión y configuración de la base de datos
│── requirements.txt # Dependencias del proyecto
├── frontend/
│ ├── app.js # Lógica front-end y CRUD
│ └── styles.css # Estilos del proyecto
  └── index.html # Interfaz de usuario


---

## ⚡ Funcionalidades

- **CRUD completo**: Crear, Leer, Actualizar, Eliminar productos.  
- **Interfaz interactiva**: Tabla que se actualiza automáticamente al modificar datos.  
- **Validación de datos**: Evita campos vacíos o cantidades negativas.  
- **Mensajes de éxito/error**: Al agregar, actualizar o eliminar productos.  
- **ID único automático**: Cada producto recibe un ID único y consecutivo.  

---

## 🚀 Instalación y ejecución

1. Clonar el repositorio:

```bash
git clone https://github.com/juanpablolm-2111/Inventario-Web.git
cd Inventario-Web

2. Crear un entorno virtual (opcional pero recomendado):

python -m venv venv

3. Activar el entorno virtual:

Windows:

venv\Scripts\activate


Linux / Mac:

source venv/bin/activate

4. Instalar dependencias:

pip install -r requirements.txt


5. Ejecutar la API:

python -m uvicorn main:app --reload


6. Abrir la interfaz web en el navegador:

http://127.0.0.1:8000

📝 Cómo usarlo

Agregar un producto llenando el formulario y presionando Agregar.

Editar un producto haciendo clic en Editar en la tabla, modificar los campos y presionar Actualizar.

Eliminar un producto con el botón Eliminar y confirmando la acción.

Todos los cambios se reflejan inmediatamente en la tabla y se guardan en la base de datos.