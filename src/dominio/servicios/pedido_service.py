from src.dominio.entidades.pedido import Pedido, EstadoPedido
from src.dominio.eventos.dominio_eventos import PedidoConfirmadoEvent


class PedidoService:
    def confirmar(self, pedido: Pedido) -> PedidoConfirmadoEvent:
        pedido.confirmar()
        return PedidoConfirmadoEvent(pedido_id=pedido.id)
    
    def cancelar(self, pedido: Pedido):
        pedido.cancelar()
    
    def iniciar_preparacion(self, pedido: Pedido):
        if pedido.estado != EstadoPedido.CONFIRMADO:
            raise ValueError("Solo se puede iniciar preparación de pedidos confirmados")
        pedido.estado = EstadoPedido.EN_PREPARACION
    
    def marcar_listo(self, pedido: Pedido):
        pedido.marcar_listo()
    
    def entregar(self, pedido: Pedido):
        if pedido.estado != EstadoPedido.LISTO:
            raise ValueError("Solo se pueden entregar pedidos marcados como listos")
        pedido.estado = EstadoPedido.ENTREGADO