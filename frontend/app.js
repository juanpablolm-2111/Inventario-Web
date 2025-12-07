/* ================= VARIABLES GLOBALES ================= */

/* Lista local de productos, inicializada vacía.
   En este ejemplo usamos un arreglo para simular la base de datos.
   En un proyecto real se reemplazaría con fetch() a la API. */
let productos = [];

/* Referencias a elementos del DOM */
const formulario = document.getElementById("producto-form"); // Formulario principal
const inputId = document.getElementById("producto-id"); // Input oculto para edición
const inputNombre = document.getElementById("nombre"); // Input de nombre
const inputCantidad = document.getElementById("cantidad"); // Input de cantidad
const submitBtn = document.getElementById("submit-btn"); // Botón Agregar/Actualizar
const cancelBtn = document.getElementById("cancel-btn"); // Botón Cancelar
const tbody = document.querySelector("#productos-table tbody"); // Cuerpo de la tabla
const mensajeDiv = document.getElementById("mensaje"); // Div para mensajes

/* ================= FUNCIONES ================= */

/* Función para mostrar mensajes al usuario */
function mostrarMensaje(texto, tipo = "exito") {
  mensajeDiv.textContent = texto; // Establece el texto
  mensajeDiv.className = tipo; // Aplica clase "exito" o "error" para el CSS
  mensajeDiv.style.display = "block"; // Muestra el div

  // Oculta el mensaje automáticamente después de 3 segundos
  setTimeout(() => {
    mensajeDiv.style.display = "none";
  }, 3000);
}

/* Función para generar el próximo ID */
function generarId() {
  // Si no hay productos, empieza con 1
  if (productos.length === 0) return 1;

  // Encuentra el máximo ID existente y suma 1
  const ids = productos.map(p => p.id);
  return Math.max(...ids) + 1;
}

/* Función para limpiar el formulario */
function limpiarFormulario() {
  inputId.value = ""; // Limpiar ID oculto
  inputNombre.value = ""; // Limpiar nombre
  inputCantidad.value = ""; // Limpiar cantidad
  submitBtn.textContent = "Agregar"; // Cambiar botón a "Agregar"
  cancelBtn.style.display = "none"; // Ocultar botón cancelar
}

/* Función para cargar los productos en la tabla */
function cargarProductos() {
  tbody.innerHTML = ""; // Limpiar tabla antes de llenarla

  // Recorrer cada producto y crear fila
  productos.forEach(producto => {
    const fila = document.createElement("tr"); // Crear fila
    fila.innerHTML = `
      <td>${producto.id}</td>
      <td>${producto.nombre}</td>
      <td>${producto.cantidad}</td>
      <td>
        <button class="editar" onclick="editarProducto(${producto.id})">Editar</button>
        <button class="eliminar" onclick="eliminarProducto(${producto.id})">Eliminar</button>
      </td>
    `;
    tbody.appendChild(fila); // Agregar fila a la tabla
  });
}

/* ================= FUNCIONES CRUD ================= */

/* Agregar o actualizar producto */
function agregarOActualizarProducto(e) {
  e.preventDefault(); // Evita que el formulario se recargue

  const nombre = inputNombre.value.trim();
  const cantidad = parseInt(inputCantidad.value);

  // Validaciones básicas
  if (nombre === "" || isNaN(cantidad) || cantidad < 0) {
    mostrarMensaje("Datos inválidos", "error");
    return;
  }

  const id = inputId.value;

  if (id) {
    // ================= ACTUALIZAR =================
    const producto = productos.find(p => p.id === parseInt(id));
    if (producto) {
      producto.nombre = nombre;
      producto.cantidad = cantidad;
      mostrarMensaje("Producto actualizado");
    }
  } else {
    // ================= AGREGAR =================
    const nuevoProducto = {
      id: generarId(),
      nombre: nombre,
      cantidad: cantidad
    };
    productos.push(nuevoProducto);
    mostrarMensaje("Producto agregado");
  }

  limpiarFormulario(); // Limpiar formulario después de acción
  cargarProductos(); // Recargar tabla
}

/* Función para editar producto */
function editarProducto(id) {
  const producto = productos.find(p => p.id === id);
  if (!producto) return;

  inputId.value = producto.id; // Guardar ID en input oculto
  inputNombre.value = producto.nombre; // Rellenar nombre
  inputCantidad.value = producto.cantidad; // Rellenar cantidad
  submitBtn.textContent = "Actualizar"; // Cambiar botón
  cancelBtn.style.display = "inline-block"; // Mostrar botón cancelar
}

/* Función para eliminar producto */
function eliminarProducto(id) {
  // Confirmación antes de eliminar
  if (!confirm("¿Seguro que deseas eliminar este producto?")) return;

  productos = productos.filter(p => p.id !== id); // Filtra el producto eliminado
  cargarProductos(); // Recargar tabla
  mostrarMensaje("Producto eliminado");
}

/* Función para cancelar edición */
function cancelarEdicion() {
  limpiarFormulario(); // Limpia formulario y vuelve a estado inicial
}

/* ================= EVENTOS ================= */

// Cuando se envía el formulario (Agregar/Actualizar)
formulario.addEventListener("submit", agregarOActualizarProducto);

// Cuando se hace clic en cancelar
cancelBtn.addEventListener("click", cancelarEdicion);

// ================= INICIALIZACIÓN =================
cargarProductos(); // Cargar tabla al iniciar (estará vacía al principio)