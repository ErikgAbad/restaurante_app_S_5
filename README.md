# 📌 Sistema de Gestión de Restaurante

**Estudiante:** Erikg Abad

**Cédula / Identificación:** 1900862044

**Universidad:** Universidad Estatal Amazónica

**Carrera:** Tecnologías de la Información

**Asignatura:** Programación Orientada a Objetos

**Docente:** Kevin Bolívar Lascano Sánchez

**Fecha:** 27 de junio de 2026

---

## 📖 Descripción
Este proyecto corresponde a la actividad de la Semana 5. Se desarrolló una aplicación en Python para gestionar la información básica de un restaurante, permitiendo registrar productos y clientes. Se aplicó el paradigma de **Programación Orientada a Objetos**, organizando el código de forma modular para que sea claro, ordenado y fácil de mantener.

---

## 📂 Estructura del Proyecto
restaurante_app/

├── modelos/

│ ├── init.py

│ ├── producto.py

│ └── cliente.py

├── servicios/

│ ├── init.py

│ └── restaurante.py

├── main.py

└── README.md


---

## 🚀 Funcionalidades
- Registrar productos con sus datos completos
- Registrar clientes con su información de contacto
- Almacenar los datos en listas dinámicas
- Mostrar toda la información guardada de forma ordenada
- Organizar el código en clases y módulos independientes

---

## 📌 Conceptos Aplicados

### 🎯 Identificadores Descriptivos
Se usan nombres claros y significativos siguiendo las buenas prácticas de Python:
- Clases: `Producto`, `Cliente`, `Restaurante`
- Atributos: `codigo`, `nombre`, `categoria`, `precio`, `disponible`, `id_cliente`, `correo`, `telefono`, `es_frecuente`
- Métodos: `agregar_producto`, `agregar_cliente`, `mostrar_productos`, `mostrar_clientes`

---

### 📜 Tipos de Datos
Se elige el tipo de dato según la información a guardar:

| Tipo de dato | Descripción                  | Ejemplo de uso                              |
|--------------|------------------------------|---------------------------------------------|
| `str`        | Texto                        | Nombres, categorías, correos, teléfonos     |
| `int`        | Números enteros              | Código de producto, ID de cliente           |
| `float`      | Números con decimales        | Precio de los platos y bebidas              |
| `bool`       | Valor lógico (Verdadero/Falso) | Disponibilidad, si es cliente frecuente    |
| `List`       | Conjunto de elementos        | Almacenar todos los productos y clientes    |

---

### 🧩 Estructura de Clases y Código

#### 🔹 `modelos/producto.py`
```python
class Producto:
    def __init__(self, codigo: int, nombre: str, categoria: str, precio: float, disponible: bool):
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    def __str__(self) -> str:
        estado = "Disponible" if self.disponible else "No disponible"
        return f"Código: {self.codigo} | Nombre: {self.nombre} | Categoría: {self.categoria} | Precio: ${self.precio:.2f} | Estado: {estado}"

```python
       #### 🔹`cliente`

        class Cliente:
    def __init__(self, id_cliente: int, nombre: str, correo: str, telefono: str, es_frecuente: bool):
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono
        self.es_frecuente = es_frecuente

    def __str__(self) -> str:
        tipo = "Frecuente" if self.es_frecuente else "Ocasional"
        return f"ID: {self.id_cliente} | Nombre: {self.nombre} | Correo: {self.correo} | Teléfono: {self.telefono} | Tipo: {tipo}"

```python
 #### 🔹 servicios/restaurante.py
         
         from typing import List
from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self, nombre: str, direccion: str):
        self.nombre = nombre
        self.direccion = direccion
        self.lista_productos: List[Producto] = []
        self.lista_clientes: List[Cliente] = []

    def agregar_producto(self, producto: Producto) -> None:
        self.lista_productos.append(producto)

    def agregar_cliente(self, cliente: Cliente) -> None:
        self.lista_clientes.append(cliente)

    def mostrar_productos(self) -> None:
        print("\n--- LISTA DE PRODUCTOS ---")
        if not self.lista_productos:
            print("No hay productos registrados.")
            return
        for p in self.lista_productos:
            print(p)

    def mostrar_clientes(self) -> None:
        print("\n--- LISTA DE CLIENTES ---")
        if not self.lista_clientes:
            print("No hay clientes registrados.")
            return
        for c in self.lista_clientes:
            print(c)

```python
 #### 🔹    main.py

            import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.cliente import Cliente

def main():
    mi_restaurante = Restaurante("El Sabor de la Sierra", "Av. de los Volcanes N° 456, Quito")

    # Agregar productos
    mi_restaurante.agregar_producto(Producto(101, "Llapingachos con chorizo", "Plato principal", 7.80, True))
    mi_restaurante.agregar_producto(Producto(102, "Fritada con mote", "Plato principal", 9.50, True))
    mi_restaurante.agregar_producto(Producto(201, "Jugo de mora", "Bebida", 2.25, True))
    mi_restaurante.agregar_producto(Producto(301, "Dulce de higos", "Postre", 3.10, False))

    # Agregar clientes
    mi_restaurante.agregar_cliente(Cliente(5001, "Ana María Torres", "ana@correo.com", "0998745612", True))
    mi_restaurante.agregar_cliente(Cliente(5002, "Luis Méndez", "luis@correo.com", "0984125793", False))

    # Mostrar información
    print("=" * 60)
    print(f"SISTEMA DE GESTIÓN: {mi_restaurante.nombre}")
    print(f"Dirección: {mi_restaurante.direccion}")
    print("=" * 60)

    mi_restaurante.mostrar_productos()
    mi_restaurante.mostrar_clientes()

if __name__ == "__main__":
    main()

```python
#### 🔹Ejecución del Programa

Abrir la terminal en la carpeta raíz del proyecto
Ejecutar el comando:
Run
python main.py

📤 Salida en Consola

============================================================
SISTEMA DE GESTIÓN: El Sabor de la Sierra
Dirección: Av. de los Volcanes N° 456, Quito
============================================================

--- LISTA DE PRODUCTOS ---
Código: 101 | Nombre: Llapingachos con chorizo | Categoría: Plato principal | Precio: $7.80 | Estado: Disponible
Código: 102 | Nombre: Fritada con mote | Categoría: Plato principal | Precio: $9.50 | Estado: Disponible
Código: 201 | Nombre: Jugo de mora | Categoría: Bebida | Precio: $2.25 | Estado: Disponible
Código: 301 | Nombre: Dulce de higos | Categoría: Postre | Precio: $3.10 | Estado: No disponible

--- LISTA DE CLIENTES ---
ID: 5001 | Nombre: Ana María Torres | Correo: ana@correo.com | Teléfono: 0998745612 | Tipo: Frecuente
ID: 5002 | Nombre: Luis Méndez | Correo: luis@correo.com | Teléfono: 0984125793 | Tipo: Ocasional


💡 Reflexión
El uso de identificadores claros y descriptivos facilita la lectura y comprensión del código sin necesidad de explicaciones extras. Al elegir tipos de datos adecuados evitamos errores y garantizamos que la información se almacene correctamente. Las listas permiten manejar cualquier cantidad de productos y clientes de forma sencilla.
Organizar el proyecto en módulos y clases hace que el código sea ordenado, fácil de mantener y listo para agregar nuevas funciones en el futuro.