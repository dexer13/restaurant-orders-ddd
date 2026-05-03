from typing import List
from datetime import datetime
from enum import Enum
import uuid


class EstadoPedido(str, Enum):
    PENDIENTE = "pendiente"
    CONFIRMADO = "confirmado"
    EN_PREPARACION = "en_preparacion"
    LISTO = "listo"
    ENTREGADO = "entregado"
    CANCELADO = "cancelado"


class LineaPedido:
    def __init__(self, menu_item_id: str, nombre: str, cantidad: int, precio_unitario: float):
        self.id = str(uuid.uuid4())
        self.menu_item_id = menu_item_id
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario
    
    @property
    def subtotal(self) -> float:
        return self.cantidad * self.precio_unitario


class Pedido:
    def __init__(self, cliente_id: str, cliente_nombre: str):
        self.id = str(uuid.uuid4())
        self.cliente_id = cliente_id
        self.cliente_nombre = cliente_nombre
        self.lineas: List[LineaPedido] = []
        self.estado = EstadoPedido.PENDIENTE
        self.fecha_creacion = datetime.now()
        self.fecha_actualizacion = datetime.now()
    
    def agregar_linea(self, menu_item_id: str, nombre: str, cantidad: int, precio_unitario: float):
        linea = LineaPedido(menu_item_id, nombre, cantidad, precio_unitario)
        self.lineas.append(linea)
        self.fecha_actualizacion = datetime.now()
    
    def eliminar_linea(self, linea_id: str):
        self.lineas = [l for l in self.lineas if l.id != linea_id]
        self.fecha_actualizacion = datetime.now()
    
    @property
    def total(self) -> float:
        return sum(linea.subtotal for linea in self.lineas)
    
    def confirmar(self):
        if self.estado != EstadoPedido.PENDIENTE:
            raise ValueError(f"No se puede confirmar un pedido en estado {self.estado}")
        self.estado = EstadoPedido.CONFIRMADO
        self.fecha_actualizacion = datetime.now()
    
    def iniciar_preparacion(self):
        if self.estado != EstadoPedido.CONFIRMADO:
            raise ValueError(f"No se puede iniciar preparación en estado {self.estado}")
        self.estado = EstadoPedido.EN_PREPARACION
        self.fecha_actualizacion = datetime.now()
    
    def marcar_listo(self):
        if self.estado != EstadoPedido.EN_PREPARACION:
            raise ValueError(f"No se puede marcar como listo en estado {self.estado}")
        self.estado = EstadoPedido.LISTO
        self.fecha_actualizacion = datetime.now()
    
    def entregar(self):
        if self.estado != EstadoPedido.LISTO:
            raise ValueError(f"No se puede entregar en estado {self.estado}")
        self.estado = EstadoPedido.ENTREGADO
        self.fecha_actualizacion = datetime.now()
    
    def cancelar(self):
        if self.estado in (EstadoPedido.ENTREGADO,):
            raise ValueError(f"No se puede cancelar un pedido {self.estado}")
        self.estado = EstadoPedido.CANCELADO
        self.fecha_actualizacion = datetime.now()
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "cliente_id": self.cliente_id,
            "cliente_nombre": self.cliente_nombre,
            "lineas": [
                {
                    "id": l.id,
                    "menu_item_id": l.menu_item_id,
                    "nombre": l.nombre,
                    "cantidad": l.cantidad,
                    "precio_unitario": l.precio_unitario,
                    "subtotal": l.subtotal
                }
                for l in self.lineas
            ],
            "estado": self.estado.value,
            "total": self.total,
            "fecha_creacion": self.fecha_creacion.isoformat(),
            "fecha_actualizacion": self.fecha_actualizacion.isoformat()
        }