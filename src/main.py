from fastapi import FastAPI
from src.pedidos.api.rutas.pedidos import router as pedidos_router
from src.clientes.api.rutas.clientes import router as clientes_router
from src.menu.api.rutas.menu import router as menu_router

app = FastAPI(
    title="Restaurant Orders API",
    description="API para gestionar pedidos de restaurante con arquitectura DDD",
    version="1.0.0"
)

app.include_router(pedidos_router)
app.include_router(clientes_router)
app.include_router(menu_router)


@app.get("/health")
def health_check():
    return {"status": "healthy"}