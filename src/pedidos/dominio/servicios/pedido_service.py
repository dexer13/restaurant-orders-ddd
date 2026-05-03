from src.pedidos.dominio.entidades.pedido import Pedido, EstadoPedido
from src.pedidos.dominio.eventos.pedido_eventos import PedidoConfirmadoEvent


class PedidoService:
    def confirmar(self, pedido: Pedido) -> PedidoConfirmadoEvent:
        pedido.confirmar()
        return PedidoConfirmadoEvent(pedido_id=pedido.id)
    
    def iniciar_preparacion(self, pedido: Pedido):
        pedido.iniciar_preparacion()
    
    def marcar_listo(self, pedido: Pedido):
        pedido.marcar_listo()
    
    def entregar(self, pedido: Pedido):
        pedido.entregar()
    
    def cancelar(self, pedido: Pedido):
        pedido.cancelar()