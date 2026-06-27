from typing import List
from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """Clase para gestionar productos y clientes"""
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