from fastapi import FastAPI
from src.api.rutas.pedidos import router as pedidos_router
from src.api.rutas.clientes import router as clientes_router

app = FastAPI(
    title="Restaurant Orders API",
    description="API para gestionar pedidos de restaurante con arquitectura DDD",
    version="1.0.0"
)

app.include_router(pedidos_router)
app.include_router(clientes_router)


@app.get("/health")
def health_check():
    return {"status": "healthy"}