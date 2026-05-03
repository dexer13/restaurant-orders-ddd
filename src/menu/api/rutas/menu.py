from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import uuid
from src.menu.dominio.entidades.menu_item import MenuItem, Categoria

router = APIRouter(prefix="/menu", tags=["menu"])

_menu = {}


class MenuItemRequest(BaseModel):
    nombre: str
    descripcion: str
    precio: float
    categoria: Categoria
    disponible: bool = True


class MenuItemResponse(BaseModel):
    id: str
    nombre: str
    descripcion: str
    precio: float
    categoria: str
    disponible: bool


@router.post("/", response_model=MenuItemResponse)
def crear_menu_item(request: MenuItemRequest):
    item = MenuItem(
        nombre=request.nombre,
        descripcion=request.descripcion,
        precio=request.precio,
        categoria=request.categoria,
        disponible=request.disponible
    )
    _menu[item.id] = item
    return MenuItemResponse(**item.to_dict())


@router.get("/", response_model=List[MenuItemResponse])
def listar_menu():
    return [MenuItemResponse(**m.to_dict()) for m in _menu.values()]


@router.get("/{item_id}", response_model=MenuItemResponse)
def obtener_menu_item(item_id: str):
    if item_id not in _menu:
        raise HTTPException(status_code=404, detail="Item no encontrado")
    return MenuItemResponse(**_menu[item_id].to_dict())


@router.get("/categoria/{categoria}", response_model=List[MenuItemResponse])
def listar_por_categoria(categoria: Categoria):
    return [MenuItemResponse(**m.to_dict()) for m in _menu.values() if m.categoria == categoria]