class Cliente:
    """Clase que representa un cliente registrado"""
    def __init__(self, id_cliente: int, nombre: str, correo: str, telefono: str, es_frecuente: bool):
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono
        self.es_frecuente = es_frecuente

    def __str__(self) -> str:
        tipo = "Frecuente" if self.es_frecuente else "Ocasional"
        return f"ID: {self.id_cliente} | Nombre: {self.nombre} | Correo: {self.correo} | Teléfono: {self.telefono} | Tipo: {tipo}"