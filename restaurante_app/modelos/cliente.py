# modelos/cliente.py

class Cliente:
    def __init__(self, cedula: str, nombre_completo: str, visitas_realizadas: int, es_frecuente: bool):
        """
        Identificadores descriptivos en snake_case para la entidad Cliente.
        """
        self.cedula: str = cedula
        self.nombre_completo: str = nombre_completo
        self.visitas_realizadas: int = visitas_realizadas
        self.es_frecuente: bool = es_frecuente

    def __str__(self) -> str:
        tipo = "Cliente VIP ⭐" if self.es_frecuente else "Cliente Nuevo"
        return f"👤 {self.nombre_completo} (C.I: {self.cedula}) | Visitas: {self.visitas_realizadas} | Tipo: {tipo}"