# Coverage Report

## Resumen Ejecutivo

| Métrica | Valor |
|---------|------|
| **Coverage Total** | **80%** |
| Líneas Totales | 205 |
| Líneas Cubiertas | 164 |
| Líneas Sin Cubrir | 41 |

## Coverage por Módulo

| Módulo | Cobertura | Estado |
|--------|----------|--------|
| `src/aplicacion/casos_uso/crear_pedido.py` | 100% | ✅ |
| `src/dominio/entidades/__init__.py` | 100% | ✅ |
| `src/dominio/value_objects/__init__.py` | 100% | ✅ |
| `src/dominio/entidades/pedido.py` | 86% | ⚠️ |
| `src/dominio/eventos/dominio_eventos.py` | 82% | ⚠️ |
| `src/dominio/repositorios/interfaces.py` | 75% | ⚠️ |
| `src/infraestructura/repositorios/pedido_repository_impl.py` | 72% | ⚠️ |
| `src/dominio/servicios/pedido_service.py` | 61% | ⚠️ |
| `src/dominio/value_objects/dinero.py` | 53% | ❌ |
| `src/dominio/entidades/cliente.py` | 44% | ❌ |

## Detalle de Cobertura

### 100% - Casos de Uso
- `CrearPedidoUseCase` - Completo
- `AgregarLineaPedidoUseCase` - Completo
- `ConfirmarPedidoUseCase` - Completo

### areas con Cobertura Menor

**Value Objects (53%)**
- `Dinero` - Solo testeado parcialmente, falta测试 de operaciones aritméticas

**Entidades (44-86%)**
- `Cliente` - Solo entidad básica, sin casos de uso aún
- `Pedido` - Faltan transiciones de estado (marcar_listo, iniciar_preparacion)

**Servicios de Dominio (61%)**
- `PedidoService` - Faltan métodos: iniciar_preparacion, marcar_listo, entregar

## Tests Incluidos

- 9 tests totales
- Todos pasando ✅

##Cómo Ver el Reporte HTML

Abrir `tests/documentation/coverage-html/index.html` en un navegador web.

Ejecutar novamente:
```bash
docker compose exec -e PYTHONPATH=. api pytest tests/test_casos_uso.py --cov=src --cov-report=term-missing --cov-report=html:tests/documentation/coverage-html
```