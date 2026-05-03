# Windows Context - Restaurant Orders DDD

**Fecha/Hora:** 03/05/2026 12:34 PM

---

## Resumen del Proyecto

Sistema de pedidos de restaurante con arquitectura **DDD (Domain-Driven Design)** en Python/FastAPI.

## Estructura de Bounded Contexts

```
src/
├── pedidos/      # Gestión de pedidos
├── clientes/    # CRM de clientes
└── menu/        # Catálogo de menú
```

## Tech Stack

- **Framework:** FastAPI
- **Lenguaje:** Python 3.11
- **Dependency Manager:** Poetry
- **Container:** Docker
- **Testing:** pytest (11 tests, 80% coverage)

## Endpoints API

| Endpoint | Método | Descripción |
|----------|--------|-------------|
| `/pedidos/` | POST | Crear pedido |
| `/pedidos/` | GET | Listar pedidos |
| `/pedidos/{id}` | GET | Obtener pedido |
| `/pedidos/{id}/lineas` | POST | Agregar línea |
| `/pedidos/{id}/confirmar` | POST | Confirmar pedido |
| `/pedidos/{id}/cancelar` | POST | Cancelar pedido |
| `/clientes/` | POST | Crear cliente |
| `/clientes/` | GET | Listar clientes |
| `/menu/` | POST | Crear item menú |
| `/menu/` | GET | Listar menú |

## Estados del Pedido

```
pendiente → confirmado → en_preparacion → listo → entregado
                                              ↓
                                         cancelado
```

## Decisions Arquitecturales

1. **Bounded Contexts separados** -Para escalabilidad futura
2. **In-memory repository** - Solo para desarrollo
3. **Value Objects** - Dinero con precisión decimal
4. **Eventos de dominio** - Para auditoría

## Comandos Útiles

```bash
# Levantar API
docker compose up --build -d

# Tests
docker compose exec -e PYTHONPATH=. api pytest tests/ -v

# Coverage
docker compose exec -e PYTHONPATH=. api pytest --cov=src --cov-report=term-missing
```

## Links

- **Repository:** https://github.com/dexer13/restaurant-orders-ddd
- **API Docs:** http://localhost:8000/docs
- **Health:** http://localhost:8000/health