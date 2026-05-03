from typing import List, Optional
from src.pedidos.dominio.entidades.pedido import Pedido
from src.pedidos.dominio.repositorios.pedido_repository import PedidoRepository


class InMemoryPedidoRepository(PedidoRepository):
    def __init__(self):
        self._pedidos: dict = {}
    
    def guardar(self, pedido: Pedido) -> Pedido:
        self._pedidos[pedido.id] = pedido
        return pedido
    
    def buscar_por_id(self, pedido_id: str) -> Optional[Pedido]:
        return self._pedidos.get(pedido_id)
    
    def buscar_todos(self) -> List[Pedido]:
        return list(self._pedidos.values())
    
    def eliminar(self, pedido_id: str) -> bool:
        if pedido_id in self._pedidos:
            del self._pedidos[pedido_id]
            return True
        return False