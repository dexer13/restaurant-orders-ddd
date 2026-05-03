from typing import List
from src.dominio.entidades.pedido import Pedido
from src.dominio.eventos.dominio_eventos import PedidoCreadoEvent


class CrearPedidoInput:
    def __init__(self, cliente_id: str, cliente_nombre: str):
        self.cliente_id = cliente_id
        self.cliente_nombre = cliente_nombre


class CrearPedidoUseCase:
    def __init__(self, pedido_repository):
        self.pedido_repository = pedido_repository
    
    def ejecutar(self, input_dto: CrearPedidoInput) -> PedidoCreadoEvent:
        pedido = Pedido(
            cliente_id=input_dto.cliente_id,
            cliente_nombre=input_dto.cliente_nombre
        )
        self.pedido_repository.guardar(pedido)
        return PedidoCreadoEvent(
            pedido_id=pedido.id,
            cliente_id=pedido.cliente_id,
            total=pedido.total
        )


class AgregarLineaPedidoInput:
    def __init__(self, pedido_id: str, menu_item_id: str, nombre: str, cantidad: int, precio_unitario: float):
        self.pedido_id = pedido_id
        self.menu_item_id = menu_item_id
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario


class AgregarLineaPedidoUseCase:
    def __init__(self, pedido_repository):
        self.pedido_repository = pedido_repository
    
    def ejecutar(self, input_dto: AgregarLineaPedidoInput) -> Pedido:
        pedido = self.pedido_repository.buscar_por_id(input_dto.pedido_id)
        if not pedido:
            raise ValueError(f"Pedido {input_dto.pedido_id} no encontrado")
        pedido.agregar_linea(
            menu_item_id=input_dto.menu_item_id,
            nombre=input_dto.nombre,
            cantidad=input_dto.cantidad,
            precio_unitario=input_dto.precio_unitario
        )
        self.pedido_repository.guardar(pedido)
        return pedido


class ConfirmarPedidoInput:
    def __init__(self, pedido_id: str):
        self.pedido_id = pedido_id


class ConfirmarPedidoUseCase:
    def __init__(self, pedido_repository, pedido_service):
        self.pedido_repository = pedido_repository
        self.pedido_service = pedido_service
    
    def ejecutar(self, input_dto: ConfirmarPedidoInput) -> Pedido:
        pedido = self.pedido_repository.buscar_por_id(input_dto.pedido_id)
        if not pedido:
            raise ValueError(f"Pedido {input_dto.pedido_id} no encontrado")
        self.pedido_service.confirmar(pedido)
        self.pedido_repository.guardar(pedido)
        return pedido