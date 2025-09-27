"""
Script para ejecutar la aplicación localmente sin Docker
"""
import uvicorn
from main import app

if __name__ == "__main__":
    print("🚀 Iniciando Sistema de Gestión de Productos de Panadería")
    print("📖 Documentación disponible en: http://localhost:8000/docs")
    print("🔧 ReDoc disponible en: http://localhost:8000/redoc")
    print("💡 Para insertar datos de prueba, ejecuta: python seed_data.py")
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
