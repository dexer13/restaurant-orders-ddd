from abc import ABC, abstractmethod
from typing import List, Optional
from src.pedidos.dominio.entidades.pedido import Pedido


class PedidoRepository(ABC):
    @abstractmethod
    def guardar(self, pedido: Pedido) -> Pedido:
        pass
    
    @abstractmethod
    def buscar_por_id(self, pedido_id: str) -> Optional[Pedido]:
        pass
    
    @abstractmethod
    def buscar_todos(self) -> List[Pedido]:
        pass
    
    @abstractmethod
    def eliminar(self, pedido_id: str) -> bool:
        pass