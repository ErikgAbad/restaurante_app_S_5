# Agregamos estas líneas para que Python encuentre las carpetas sin errores
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Ahora las importaciones funcionarán perfecto
from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.cliente import Cliente


def main():
    # Crear restaurante
    mi_restaurante = Restaurante("El Sabor de la Sierra", "Av. de los Volcanes N° 456, Quito")

    # Crear y agregar productos
    mi_restaurante.agregar_producto(Producto(101, "Llapingachos con chorizo", "Plato principal", 7.80, True))
    mi_restaurante.agregar_producto(Producto(102, "Fritada con mote", "Plato principal", 9.50, True))
    mi_restaurante.agregar_producto(Producto(201, "Jugo de mora", "Bebida", 2.25, True))
    mi_restaurante.agregar_producto(Producto(301, "Dulce de higos", "Postre", 3.10, False))

    # Crear y agregar clientes
    mi_restaurante.agregar_cliente(Cliente(5001, "Ana María Torres", "ana@correo.com", "0998745612", True))
    mi_restaurante.agregar_cliente(Cliente(5002, "Luis Méndez", "luis@correo.com", "0984125793", False))

    # Mostrar todo
    print("=" * 60)
    print(f"SISTEMA DE GESTIÓN: {mi_restaurante.nombre}")
    print(f"Dirección: {mi_restaurante.direccion}")
    print("=" * 60)

    mi_restaurante.mostrar_productos()
    mi_restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()