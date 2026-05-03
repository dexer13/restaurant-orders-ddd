from enum import Enum
import uuid


class Categoria(str, Enum):
    ENTRADA = "entrada"
    PLATO_PRINCIPAL = "plato_principal"
    BEBIDA = "bebida"
    POSTRE = "postre"


class MenuItem:
    def __init__(self, nombre: str, descripcion: str, precio: float, categoria: Categoria, disponible: bool = True):
        self.id = str(uuid.uuid4())
        self.nombre = nombre
        self.descripcion = descripcion
        self.precio = precio
        self.categoria = categoria
        self.disponible = disponible
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nombre": self.nombre,
            "descripcion": self.descripcion,
            "precio": self.precio,
            "categoria": self.categoria.value,
            "disponible": self.disponible
        }