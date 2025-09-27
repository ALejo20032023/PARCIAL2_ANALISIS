"""
Versión de la aplicación que funciona sin base de datos para demostración
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config import APP_NAME, VERSION

# Crear la aplicación FastAPI
app = FastAPI(
    title=APP_NAME,
    description="API REST para gestión de productos de panadería con operaciones CRUD",
    version=VERSION,
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    """
    Endpoint raíz de la API
    """
    return {
        "message": "Sistema de Gestión de Productos de Panadería",
        "version": VERSION,
        "docs": "/docs",
        "redoc": "/redoc",
        "status": "API funcionando correctamente (modo demo sin base de datos)"
    }

@app.get("/health")
def health_check():
    """
    Endpoint para verificar el estado de la API
    """
    return {"status": "healthy", "message": "API funcionando correctamente"}

# Endpoints de demostración (sin base de datos)
@app.get("/api/v1/productos/")
def get_productos_demo():
    """
    Obtener lista de productos (DEMO)
    """
    return {
        "productos": [
            {
                "id": 1,
                "nombre": "Pan Francés",
                "sku": "PAN-0001",
                "categoria": "Pan",
                "precio_unitario": 1.25,
                "stock": 120,
                "disponible": True,
                "fecha_registro": "2024-01-01T00:00:00",
                "fecha_actualizacion": "2024-01-01T00:00:00"
            },
            {
                "id": 2,
                "nombre": "Croissant",
                "sku": "PAS-0101",
                "categoria": "Pastelería",
                "precio_unitario": 2.75,
                "stock": 60,
                "disponible": True,
                "fecha_registro": "2024-01-01T00:00:00",
                "fecha_actualizacion": "2024-01-01T00:00:00"
            }
        ],
        "total": 2
    }

@app.get("/api/v1/productos/{producto_id}")
def get_producto_demo(producto_id: int):
    """
    Obtener producto por ID (DEMO)
    """
    if producto_id == 1:
        return {
            "id": 1,
            "nombre": "Pan Francés",
            "sku": "PAN-0001",
            "categoria": "Pan",
            "precio_unitario": 1.25,
            "stock": 120,
            "disponible": True,
            "fecha_registro": "2024-01-01T00:00:00",
            "fecha_actualizacion": "2024-01-01T00:00:00"
        }
    else:
        return {"error": "Producto no encontrado"}

@app.post("/api/v1/productos/")
def create_producto_demo():
    """
    Crear producto (DEMO)
    """
    return {
        "message": "Endpoint de creación funcionando (modo demo)",
        "note": "Para funcionalidad completa, configurar base de datos PostgreSQL"
    }

@app.put("/api/v1/productos/{producto_id}")
def update_producto_demo(producto_id: int):
    """
    Actualizar producto (DEMO)
    """
    return {
        "message": f"Endpoint de actualización funcionando para producto {producto_id} (modo demo)",
        "note": "Para funcionalidad completa, configurar base de datos PostgreSQL"
    }

@app.delete("/api/v1/productos/{producto_id}")
def delete_producto_demo(producto_id: int):
    """
    Eliminar producto (DEMO)
    """
    return {
        "message": f"Endpoint de eliminación funcionando para producto {producto_id} (modo demo)",
        "note": "Para funcionalidad completa, configurar base de datos PostgreSQL"
    }

if __name__ == "__main__":
    import uvicorn
    print("🚀 Iniciando Sistema de Gestión de Productos de Panadería (MODO DEMO)")
    print("📖 Documentación disponible en: http://localhost:8000/docs")
    print("🔧 ReDoc disponible en: http://localhost:8000/redoc")
    print("💡 Esta es una versión demo sin base de datos")
    
    uvicorn.run(app, host="0.0.0.0", port=8000)
