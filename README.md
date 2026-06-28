# Sistema de Gestión de Restaurante - Semana 5 POO

### Datos del Estudiante
* **Nombre Completo:** Kerly Katherine Socola Suarez
* **Asignatura:** Programación Orientada a Objetos
* **Institución:** Universidad Estatal Amazónica
* **Semestre:** Segundo Semestre

---

## 📝 Descripción del Sistema
Este proyecto consiste en una aplicación modular desarrollada en Python que simula la gestión interna de un restaurante ("Asadero Amazonia"). El sistema permite administrar un catálogo de productos alimenticios (platos y bebidas) junto con un registro de clientes. 

Su enfoque principal es aplicar las convenciones de código de Python (PEP 8), implementar identificadores significativos, utilizar anotaciones de tipo y demostrar la comunicación correcta entre paquetes modulares sin necesidad de usar menús interactivos ni bases de datos complejas.

---

## 📂 Estructura del Proyecto
El proyecto está estructurado de forma modular respetando las capas solicitadas en la guía práctica:

* **`restaurante_app/`**: Carpeta principal del proyecto.
  * **`modelos/`**: Paquete encargado de almacenar las entidades de datos básicas.
    * `__init__.py`: Archivo que inicializa el paquete.
    * `producto.py`: Define la clase `Producto` (con atributos para precio, stock y estado de disponibilidad).
    * `cliente.py`: Define la clase `Cliente` (con atributos de identificación y fidelidad).
  * **`servicios/`**: Paquete encargado de la lógica operativa.
    * `__init__.py`: Archivo que inicializa el paquete.
    * `restaurante.py`: Contiene la clase `Restaurante`, la cual gestiona las colecciones de datos.
  * **`main.py`**: Orquestador principal y punto de arranque que instancia los objetos y muestra el reporte en consola.

---

## 📊 Tipos de Datos Utilizados
Para el modelado de los atributos de las clases se emplearon los siguientes tipos de datos básicos y compuestos:
* **`str` (Texto):** Nombres de los productos, nombres de los clientes y números de cédula.
* **`int` (Entero):** Unidades de stock del inventario y el contador de visitas realizadas por los clientes.
* **`float` (Decimal):** Valores monetarios precisos para los precios del menú.
* **`bool` (Lógico):** Control de estados como la disponibilidad del plato (`disponible`) y el estatus VIP del comensal (`es_frecuente`).
* **`list` (Tipo Compuesto):** Listas dinámicas internas (`lista_productos` y `lista_clientes`) encargadas de almacenar y agrupar las referencias de los objetos creados.

---

## 💡 Reflexión Académica

### 1. Importancia de Identificadores Descriptivos
El uso de variables autoexplicativas (como `nombre_establecimiento` o `visitas_realizadas`) reduce drásticamente la carga cognitiva al leer el código fuente. Facilita que cualquier desarrollador entienda de manera inmediata el propósito de la variable sin necesidad de saturar el documento con comentarios innecesarios.

### 2. Tipos de Datos Adecuados
Asignar de manera coherente un tipo de dato previene errores lógicos en tiempo de ejecución. El uso de anotaciones explícitas de tipo (`precio: float`) funciona como un contrato claro de documentación técnica que garantiza la consistencia del flujo de operaciones de la aplicación.

### 3. Modularización y Listas
Descomponer un programa en paquetes específicos (`modelos` y `servicios`) fomenta el principio de responsabilidad única. Al combinar esta arquitectura con el uso de listas de objetos, el sistema adquiere escalabilidad, permitiendo expandir, mutar y consultar volúmenes de datos relacionados de forma limpia y ordenada desde un único punto de arranque (`main.py`).