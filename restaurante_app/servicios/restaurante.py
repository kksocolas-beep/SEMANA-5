# servicios/restaurante.py
from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self, nombre_establecimiento: str):
        self.nombre_establecimiento: str = nombre_establecimiento
        # Uso de listas como tipo de dato compuesto para almacenar los objetos
        self.lista_productos: list[Producto] = []
        self.lista_clientes: list[Cliente] = []

    def registrar_producto(self, producto: Producto) -> None:
        self.lista_productos.append(producto)
        print(f"  > [Añadido] Producto: {producto.nombre}")

    def registrar_cliente(self, cliente: Cliente) -> None:
        self.lista_clientes.append(cliente)
        print(f"  > [Registrado] Cliente: {cliente.nombre_completo}")

    def mostrar_reporte_general(self) -> None:
        """Imprime la información en consola de forma organizada."""
        print(f"\n==============================================")
        print(f" 🏪 SISTEMA DE GESTIÓN: {self.nombre_establecimiento.upper()}")
        print(f"==============================================")
        
        print("\n📜 MENÚ DEL DÍA:")
        for prod in self.lista_productos:
            print(prod)  # Llama al __str__() de Producto
            
        print("\n👥 BASE DE CLIENTES:")
        for cli in self.lista_clientes:
            print(cli)  # Llama al __str__() de Cliente
        print(f"==============================================\n")