from datetime import datetime
from typing import Final


class PedidoCreadoEvent:
    def __init__(self, pedido_id: str, cliente_id: str, total: float):
        self.pedido_id = pedido_id
        self.cliente_id = cliente_id
        self.total = total
        self.timestamp: Final[str] = datetime.now().isoformat()


class PedidoConfirmadoEvent:
    def __init__(self, pedido_id: str):
        self.pedido_id = pedido_id
        self.timestamp: Final[str] = datetime.now().isoformat()


class PedidoCanceladoEvent:
    def __init__(self, pedido_id: str, motivo: str = ""):
        self.pedido_id = pedido_id
        self.motivo = motivo
        self.timestamp: Final[str] = datetime.now().isoformat()