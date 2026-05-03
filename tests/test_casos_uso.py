import pytest
from src.pedidos.dominio.entidades.pedido import Pedido, EstadoPedido
from src.pedidos.dominio.servicios.pedido_service import PedidoService
from src.pedidos.infraestructura.repositorios.in_memory_pedido_repository import InMemoryPedidoRepository
from src.pedidos.aplicacion.casos_uso.crear_pedido import (
    CrearPedidoInput,
    CrearPedidoUseCase,
    AgregarLineaPedidoInput,
    AgregarLineaPedidoUseCase,
    ConfirmarPedidoInput,
    ConfirmarPedidoUseCase,
)


class TestCrearPedidoUseCase:
    def test_crear_pedido_genera_id(self):
        repo = InMemoryPedidoRepository()
        use_case = CrearPedidoUseCase(repo)
        
        input_dto = CrearPedidoInput(
            cliente_id="cli-001",
            cliente_nombre="Juan Pérez"
        )
        
        resultado = use_case.ejecutar(input_dto)
        
        assert resultado.pedido_id is not None
        assert resultado.cliente_id == "cli-001"
        assert resultado.total == 0.0
    
    def test_crear_pedido_se_guarda_en_repositorio(self):
        repo = InMemoryPedidoRepository()
        use_case = CrearPedidoUseCase(repo)
        
        input_dto = CrearPedidoInput(cliente_id="cli-001", cliente_nombre="Juan")
        resultado = use_case.ejecutar(input_dto)
        
        pedido_guardado = repo.buscar_por_id(resultado.pedido_id)
        assert pedido_guardado is not None
        assert pedido_guardado.estado == EstadoPedido.PENDIENTE


class TestAgregarLineaPedidoUseCase:
    def test_agregar_linea_incrementa_total(self):
        repo = InMemoryPedidoRepository()
        pedido = Pedido(cliente_id="cli-001", cliente_nombre="Juan")
        repo.guardar(pedido)
        
        use_case = AgregarLineaPedidoUseCase(repo)
        input_dto = AgregarLineaPedidoInput(
            pedido_id=pedido.id,
            menu_item_id="menu-001",
            nombre="Hamburguesa",
            cantidad=2,
            precio_unitario=10.0
        )
        
        resultado = use_case.ejecutar(input_dto)
        
        assert resultado.total == 20.0
        assert len(resultado.lineas) == 1
    
    def test_agregar_linea_pedido_inexistente(self):
        repo = InMemoryPedidoRepository()
        use_case = AgregarLineaPedidoUseCase(repo)
        
        input_dto = AgregarLineaPedidoInput(
            pedido_id="inexistente",
            menu_item_id="menu-001",
            nombre="Pizza",
            cantidad=1,
            precio_unitario=15.0
        )
        
        with pytest.raises(ValueError, match="no encontrado"):
            use_case.ejecutar(input_dto)


class TestConfirmarPedidoUseCase:
    def test_confirmar_pedido_cambia_estado(self):
        repo = InMemoryPedidoRepository()
        service = PedidoService()
        pedido = Pedido(cliente_id="cli-001", cliente_nombre="Juan")
        repo.guardar(pedido)
        
        use_case = ConfirmarPedidoUseCase(repo, service)
        input_dto = ConfirmarPedidoInput(pedido_id=pedido.id)
        
        resultado = use_case.ejecutar(input_dto)
        
        assert resultado.estado == EstadoPedido.CONFIRMADO
    
    def test_confirmar_pedido_inexistente(self):
        repo = InMemoryPedidoRepository()
        service = PedidoService()
        
        use_case = ConfirmarPedidoUseCase(repo, service)
        input_dto = ConfirmarPedidoInput(pedido_id="inexistente")
        
        with pytest.raises(ValueError, match="no encontrado"):
            use_case.ejecutar(input_dto)


class TestPedidoService:
    def test_confirmar_pedido_genera_evento(self):
        pedido = Pedido(cliente_id="cli-001", cliente_nombre="Juan")
        service = PedidoService()
        
        evento = service.confirmar(pedido)
        
        assert evento.pedido_id == pedido.id
        assert pedido.estado == EstadoPedido.CONFIRMADO
    
    def test_cancelar_pedido_permite_en_pendiente(self):
        pedido = Pedido(cliente_id="cli-001", cliente_nombre="Juan")
        service = PedidoService()
        
        service.cancelar(pedido)
        
        assert pedido.estado == EstadoPedido.CANCELADO
    
    def test_cancelar_pedido_ya_entregado_falla(self):
        pedido = Pedido(cliente_id="cli-001", cliente_nombre="Juan")
        pedido.estado = EstadoPedido.ENTREGADO
        service = PedidoService()
        
        with pytest.raises(ValueError, match="No se puede cancelar"):
            service.cancelar(pedido)
    
    def test_iniciar_preparacion(self):
        pedido = Pedido(cliente_id="cli-001", cliente_nombre="Juan")
        pedido.confirmar()
        service = PedidoService()
        
        service.iniciar_preparacion(pedido)
        
        assert pedido.estado == EstadoPedido.EN_PREPARACION
    
    def test_entregar_pedido(self):
        pedido = Pedido(cliente_id="cli-001", cliente_nombre="Juan")
        pedido.confirmar()
        pedido.iniciar_preparacion()
        pedido.marcar_listo()
        service = PedidoService()
        
        service.entregar(pedido)
        
        assert pedido.estado == EstadoPedido.ENTREGADO