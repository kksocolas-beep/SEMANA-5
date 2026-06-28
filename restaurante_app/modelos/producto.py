# modelos/producto.py

class Producto:
    def __init__(self, nombre: str, precio: float, stock: int, disponible: bool):
        """
        Atributos con tipos de datos básicos y anotaciones explícitas.
        """
        self.nombre: str = nombre
        self.precio: float = precio
        self.stock: int = stock
        self.disponible: bool = disponible

    def __str__(self) -> str:
        estado = "En Cocina" if self.disponible else "No disponible"
        return f"🍳 {self.nombre} -> Precio: ${self.precio:.2f} | Stock: {self.stock} | Estado: {estado}"