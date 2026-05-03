import uuid


class Cliente:
    def __init__(self, nombre: str, email: str, telefono: str):
        self.id = str(uuid.uuid4())
        self.nombre = nombre
        self.email = email
        self.telefono = telefono
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nombre": self.nombre,
            "email": self.email,
            "telefono": self.telefono
        }