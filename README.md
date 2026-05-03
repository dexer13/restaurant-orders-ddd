# Restaurant Orders DDD

API para gestionar pedidos de restaurante con arquitectura DDD (Domain-Driven Design).

## Estructura

```
src/
├── dominio/           # Entidades, value objects, eventos, servicios de dominio
│   ├── entidades/
│   ├── value_objects/
│   ├── eventos/
│   ├── repositorios/
│   └── servicios/
├── aplicacion/        # Casos de uso
│   └── casos_uso/
├── infraestructura/    # Implementaciones (repositorios, DB)
│   └── repositorios/
└── api/               # FastAPI routes
    └── rutas/
```

## Casos de Uso

### 1. Crear Pedido
Crea un nuevo pedido en estado `pendiente`.

**Input:** `cliente_id`, `cliente_nombre`  
**Output:** `PedidoCreadoEvent` con `pedido_id`, `cliente_id`, `total`

### 2. Agregar Línea Pedido
Agrega items al pedido.

**Input:** `pedido_id`, `menu_item_id`, `nombre`, `cantidad`, `precio_unitario`  
**Output:** `Pedido` actualizado

### 3. Confirmar Pedido
Confirma un pedido pendiente, cambiando su estado a `confirmado`.

**Input:** `pedido_id`  
**Output:** `Pedido` confirmado

### 4. Cancelar Pedido
Cancela un pedido (no permitido si ya fue `entregado`).

**Input:** `pedido_id`  
**Output:** `Pedido` cancelado

## Estados del Pedido

```
pendiente → confirmado → en_preparacion → listo → entregado
                                                    ↓
                                               cancelado
```

## API Endpoints

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/pedidos/` | Crear pedido |
| GET | `/pedidos/` | Listar pedidos |
| GET | `/pedidos/{id}` | Obtener pedido |
| POST | `/pedidos/{id}/lineas` | Agregar línea |
| POST | `/pedidos/{id}/confirmar` | Confirmar pedido |
| POST | `/pedidos/{id}/cancelar` | Cancelar pedido |

## Ejecución

```bash
# Con Docker
docker compose up --build -d

# Local
poetry install
poetry run uvicorn src.api.main:app --reload
```

## Documentación

Swagger UI: http://localhost:8000/docs