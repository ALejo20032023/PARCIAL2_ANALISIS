"""
Script para insertar datos de prueba en la base de datos
"""
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import Base, Producto
from schemas import ProductoCreate, CategoriaEnum
from decimal import Decimal

def create_sample_data():
    """Crear datos de muestra"""
    
    # Crear las tablas
    Base.metadata.create_all(bind=engine)
    
    # Crear sesión
    db = SessionLocal()
    
    try:
        # Verificar si ya existen datos
        if db.query(Producto).count() > 0:
            print("Ya existen datos en la base de datos.")
            return
        
        # Datos de prueba según las especificaciones
        sample_products = [
            {
                "nombre": "Pan Francés",
                "sku": "PAN-0001",
                "categoria": CategoriaEnum.PAN,
                "precio_unitario": Decimal("1.25"),
                "stock": 120,
                "disponible": True
            },
            {
                "nombre": "Croissant",
                "sku": "PAS-0101",
                "categoria": CategoriaEnum.PASTELERIA,
                "precio_unitario": Decimal("2.75"),
                "stock": 60,
                "disponible": True
            },
            {
                "nombre": "Café Americano",
                "sku": "BEB-0001",
                "categoria": CategoriaEnum.BEBIDAS,
                "precio_unitario": Decimal("3.50"),
                "stock": 50,
                "disponible": True
            },
            {
                "nombre": "Pan de Molde",
                "sku": "PAN-0002",
                "categoria": CategoriaEnum.PAN,
                "precio_unitario": Decimal("2.00"),
                "stock": 80,
                "disponible": True
            },
            {
                "nombre": "Tarta de Manzana",
                "sku": "PAS-0102",
                "categoria": CategoriaEnum.PASTELERIA,
                "precio_unitario": Decimal("4.50"),
                "stock": 25,
                "disponible": True
            },
            {
                "nombre": "Jugo de Naranja",
                "sku": "BEB-0002",
                "categoria": CategoriaEnum.BEBIDAS,
                "precio_unitario": Decimal("2.25"),
                "stock": 40,
                "disponible": True
            },
            {
                "nombre": "Servilletas",
                "sku": "OTH-0001",
                "categoria": CategoriaEnum.OTROS,
                "precio_unitario": Decimal("0.50"),
                "stock": 200,
                "disponible": True
            }
        ]
        
        # Insertar productos
        for product_data in sample_products:
            producto = Producto(**product_data)
            db.add(producto)
        
        # Confirmar cambios
        db.commit()
        print(f"Se insertaron {len(sample_products)} productos de prueba.")
        
    except Exception as e:
        print(f"Error al insertar datos: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_sample_data()
