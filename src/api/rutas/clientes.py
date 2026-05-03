from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
import uuid

router = APIRouter(prefix="/clientes", tags=["clientes"])

_clientes = {}


class ClienteRequest(BaseModel):
    nombre: str
    email: str
    telefono: str


class ClienteResponse(BaseModel):
    id: str
    nombre: str
    email: str
    telefono: str


@router.post("/", response_model=ClienteResponse)
def crear_cliente(request: ClienteRequest):
    cliente = {
        "id": str(uuid.uuid4()),
        "nombre": request.nombre,
        "email": request.email,
        "telefono": request.telefono
    }
    _clientes[cliente["id"]] = cliente
    return cliente


@router.get("/", response_model=List[ClienteResponse])
def listar_clientes():
    return list(_clientes.values())


@router.get("/{cliente_id}", response_model=ClienteResponse)
def obtener_cliente(cliente_id: str):
    if cliente_id not in _clientes:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return _clientes[cliente_id]