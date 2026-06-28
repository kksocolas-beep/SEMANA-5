# main.py
from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.cliente import Cliente

def ejecutar_sistema():
    # Instancia de la clase servicio
    mi_restaurante = Restaurante("Asadero Amazonia")
    
    print("--- Cargando Base de Datos del Restaurante ---\n")
    
    # NUEVOS EJEMPLOS DE PRODUCTOS (str, float, int, bool)
    prod_1 = Producto(nombre="Churrasco Ecuatoriano", precio=7.50, stock=25, disponible=True)
    prod_2 = Producto(nombre="Tilapia Frita", precio=9.00, stock=10, disponible=True)
    prod_3 = Producto(nombre="Batido de Maracuyá", precio=2.00, stock=0, disponible=False)
    
    # NUEVOS EJEMPLOS DE CLIENTES (str, str, int, bool)
    clie_1 = Cliente(cedula="1650112233", nombre_completo="Kevin Lascano", visitas_realizadas=18, es_frecuente=True)
    clie_2 = Cliente(cedula="0961223344", nombre_completo="Kerly Socola", visitas_realizadas=1, es_frecuente=False)

    # Agregar objetos a las listas mediante los métodos del servicio
    mi_restaurante.registrar_producto(prod_1)
    mi_restaurante.registrar_producto(prod_2)
    mi_restaurante.registrar_producto(prod_3)
    
    mi_restaurante.registrar_cliente(clie_1)
    mi_restaurante.registrar_cliente(clie_2)
    
    # Desplegar la información en consola
    mi_restaurante.mostrar_reporte_general()

if __name__ == "__main__":
    ejecutar_sistema()