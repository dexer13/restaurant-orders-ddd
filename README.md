# Restaurant Orders DDD

**Última actualización:** 03/05/2026 12:34 PM

> **Nota:** Para contexto completo, ver `ia_context/windows_context.md`

---

API para gestionar pedidos de restaurante con arquitectura DDD (Domain-Driven Design).

## Estructura

```
src/
├── pedidos/      # Bounded Context: Pedidos
├── clientes/    # Bounded Context: Clientes  
└── menu/        # Bounded Context: Menú
```

## Tech Stack

- **Framework:** FastAPI
- **Lenguaje:** Python 3.11
- **Testing:** pytest (11 tests, ~80% coverage)

## API Endpoints

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/pedidos/` | Crear pedido |
| GET | `/pedidos/` | Listar pedidos |
| POST | `/clientes/` | Crear cliente |
| GET | `/clientes/` | Listar clientes |
| POST | `/menu/` | Crear item menú |
| GET | `/menu/` | Listar menú |

## Ejecución

```bash
# Docker
docker compose up --build -d

# Tests
docker compose exec -e PYTHONPATH=. api pytest tests/ -v
```

## Links

- **Repository:** https://github.com/dexer13/restaurant-orders-ddd
- **Swagger UI:** http://localhost:8000/docs