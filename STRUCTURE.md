# Restaurant Orders DDD

## Estructura del Proyecto

```
restaurante-pedidos/
├── src/
│   ├── dominio/
│   │   ├── entidades/
│   │   │   ├── __init__.py
│   │   │   ├── pedido.py
│   │   │   ├── cliente.py
│   │   │   └── menu_item.py
│   │   ├── value_objects/
│   │   │   ├── __init__.py
│   │   │   ├── dinero.py
│   │   │   └── direccion.py
│   │   ├── eventos/
│   │   │   ├── __init__.py
│   │   │   └── dominio_eventos.py
│   │   ├── servicios/
│   │   │   ├── __init__.py
│   │   │   └── pedido_service.py
│   │   └── repositorios/
│   │       ├── __init__.py
│   │       └── interfaces.py
│   ├── aplicacion/
│   │   ├── casos_uso/
│   │   │   ├── __init__.py
│   │   │   ├── crear_pedido.py
│   │   │   └── confirmar_pedido.py
│   │   ├── DTOs/
│   │   │   ├── __init__.py
│   │   │   └── pedido_dto.py
│   │   └── servicios/
│   │       ├── __init__.py
│   │       └── aplicacion_service.py
│   ├── infraestructura/
│   │   ├── repositorios/
│   │   │   ├── __init__.py
│   │   │   └── pedido_repository_impl.py
│   │   └── base_datos/
│   │       ├── __init__.py
│   │       └── database.py
│   └── api/
│       ├── __init__.py
│       ├── rutas/
│       │   ├── __init__.py
│       │   └── pedidos.py
│       └── main.py
├── tests/
│   ├── __init__.py
│   └── test_pedidos.py
├── pyproject.toml
└── README.md
```