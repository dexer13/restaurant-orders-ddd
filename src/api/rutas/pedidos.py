from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Optional

from src.dominio.entidades.pedido import Pedido
from src.dominio.servicios.pedido_service import PedidoService
from src.infraestructura.repositorios.pedido_repository_impl import InMemoryPedidoRepository

router = APIRouter(prefix="/pedidos", tags=["pedidos"])

repo = InMemoryPedidoRepository()
pedido_service = PedidoService()


class LineaPedidoDTO(BaseModel):
    menu_item_id: str
    nombre: str
    cantidad: int
    precio_unitario: float


class CrearPedidoRequest(BaseModel):
    cliente_id: str
    cliente_nombre: str


class AgregarLineaRequest(BaseModel):
    pedido_id: str
    linea: LineaPedidoDTO


class PedidoResponse(BaseModel):
    id: str
    cliente_id: str
    cliente_nombre: str
    lineas: List[dict]
    estado: str
    total: float
    fecha_creacion: str
    fecha_actualizacion: str


@router.post("/", response_model=PedidoResponse)
def crear_pedido(request: CrearPedidoRequest):
    pedido = Pedido(cliente_id=request.cliente_id, cliente_nombre=request.cliente_nombre)
    repo.guardar(pedido)
    return PedidoResponse(**pedido.to_dict())


@router.get("/", response_model=List[PedidoResponse])
def listar_pedidos():
    return [PedidoResponse(**p.to_dict()) for p in repo.buscar_todos()]


@router.get("/{pedido_id}", response_model=PedidoResponse)
def obtener_pedido(pedido_id: str):
    pedido = repo.buscar_por_id(pedido_id)
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return PedidoResponse(**pedido.to_dict())


@router.post("/{pedido_id}/lineas", response_model=PedidoResponse)
def agregar_linea(pedido_id: str, request: LineaPedidoDTO):
    pedido = repo.buscar_por_id(pedido_id)
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    pedido.agregar_linea(
        menu_item_id=request.menu_item_id,
        nombre=request.nombre,
        cantidad=request.cantidad,
        precio_unitario=request.precio_unitario
    )
    repo.guardar(pedido)
    return PedidoResponse(**pedido.to_dict())


@router.post("/{pedido_id}/confirmar", response_model=PedidoResponse)
def confirmar_pedido(pedido_id: str):
    pedido = repo.buscar_por_id(pedido_id)
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    try:
        pedido_service.confirmar(pedido)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    repo.guardar(pedido)
    return PedidoResponse(**pedido.to_dict())


@router.post("/{pedido_id}/cancelar", response_model=PedidoResponse)
def cancelar_pedido(pedido_id: str):
    pedido = repo.buscar_por_id(pedido_id)
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    try:
        pedido_service.cancelar(pedido)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    repo.guardar(pedido)
    return PedidoResponse(**pedido.to_dict())