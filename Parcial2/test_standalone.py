"""
Tests independientes que no requieren base de datos
"""
import pytest
from decimal import Decimal
from pydantic import ValidationError

# Test de esquemas sin importar main.py
def test_schemas_import():
    """Test que los esquemas se pueden importar"""
    from schemas import ProductoCreate, ProductoUpdate, ProductoResponse, CategoriaEnum
    assert ProductoCreate is not None
    assert ProductoUpdate is not None
    assert ProductoResponse is not None
    assert CategoriaEnum is not None

def test_categoria_enum():
    """Test enum de categorías"""
    from schemas import CategoriaEnum
    
    assert CategoriaEnum.PAN == "Pan"
    assert CategoriaEnum.PASTELERIA == "Pastelería"
    assert CategoriaEnum.BEBIDAS == "Bebidas"
    assert CategoriaEnum.OTROS == "Otros"

def test_producto_create_valid():
    """Test crear producto con datos válidos"""
    from schemas import ProductoCreate, CategoriaEnum
    
    valid_data = {
        "nombre": "Pan Francés",
        "sku": "PAN-0001",
        "categoria": CategoriaEnum.PAN,
        "precio_unitario": Decimal("1.25"),
        "stock": 120,
        "disponible": True
    }
    
    producto = ProductoCreate(**valid_data)
    assert producto.nombre == "Pan Francés"
    assert producto.sku == "PAN-0001"
    assert producto.categoria == CategoriaEnum.PAN
    assert producto.precio_unitario == Decimal("1.25")
    assert producto.stock == 120
    assert producto.disponible == True

def test_producto_create_invalid_price():
    """Test crear producto con precio inválido"""
    from schemas import ProductoCreate, CategoriaEnum
    
    invalid_data = {
        "nombre": "Pan Francés",
        "sku": "PAN-0001",
        "categoria": CategoriaEnum.PAN,
        "precio_unitario": Decimal("-1.25"),  # Precio negativo
        "stock": 120,
        "disponible": True
    }
    
    with pytest.raises(ValidationError):
        ProductoCreate(**invalid_data)

def test_producto_create_invalid_stock():
    """Test crear producto con stock inválido"""
    from schemas import ProductoCreate, CategoriaEnum
    
    invalid_data = {
        "nombre": "Pan Francés",
        "sku": "PAN-0001",
        "categoria": CategoriaEnum.PAN,
        "precio_unitario": Decimal("1.25"),
        "stock": -10,  # Stock negativo
        "disponible": True
    }
    
    with pytest.raises(ValidationError):
        ProductoCreate(**invalid_data)

def test_producto_create_empty_name():
    """Test crear producto con nombre vacío"""
    from schemas import ProductoCreate, CategoriaEnum
    
    invalid_data = {
        "nombre": "",  # Nombre vacío
        "sku": "PAN-0001",
        "categoria": CategoriaEnum.PAN,
        "precio_unitario": Decimal("1.25"),
        "stock": 120,
        "disponible": True
    }
    
    with pytest.raises(ValidationError):
        ProductoCreate(**invalid_data)

def test_producto_create_empty_sku():
    """Test crear producto con SKU vacío"""
    from schemas import ProductoCreate, CategoriaEnum
    
    invalid_data = {
        "nombre": "Pan Francés",
        "sku": "",  # SKU vacío
        "categoria": CategoriaEnum.PAN,
        "precio_unitario": Decimal("1.25"),
        "stock": 120,
        "disponible": True
    }
    
    with pytest.raises(ValidationError):
        ProductoCreate(**invalid_data)

def test_producto_update_partial():
    """Test actualizar producto con datos parciales"""
    from schemas import ProductoUpdate
    
    update_data = {
        "nombre": "Pan Francés Actualizado",
        "precio_unitario": Decimal("1.50")
    }
    
    producto_update = ProductoUpdate(**update_data)
    assert producto_update.nombre == "Pan Francés Actualizado"
    assert producto_update.precio_unitario == Decimal("1.50")
    assert producto_update.sku is None
    assert producto_update.categoria is None
    assert producto_update.stock is None
    assert producto_update.disponible is None

def test_model_structure():
    """Test estructura del modelo"""
    from models import Producto
    
    # Verificar que el modelo tiene los campos correctos
    assert hasattr(Producto, 'id')
    assert hasattr(Producto, 'nombre')
    assert hasattr(Producto, 'sku')
    assert hasattr(Producto, 'categoria')
    assert hasattr(Producto, 'precio_unitario')
    assert hasattr(Producto, 'stock')
    assert hasattr(Producto, 'disponible')
    assert hasattr(Producto, 'fecha_registro')
    assert hasattr(Producto, 'fecha_actualizacion')

def test_crud_import():
    """Test que CRUD se puede importar"""
    from crud import ProductoCRUD
    assert ProductoCRUD is not None
    assert hasattr(ProductoCRUD, 'create_producto')
    assert hasattr(ProductoCRUD, 'get_producto')
    assert hasattr(ProductoCRUD, 'get_productos')
    assert hasattr(ProductoCRUD, 'update_producto')
    assert hasattr(ProductoCRUD, 'delete_producto')

def test_routes_import():
    """Test que las rutas se pueden importar"""
    from routes import router
    assert router is not None

def test_config_import():
    """Test que la configuración se puede importar"""
    from config import DATABASE_URL, APP_NAME, VERSION
    assert DATABASE_URL is not None
    assert APP_NAME is not None
    assert VERSION is not None

def test_database_import():
    """Test que la configuración de base de datos se puede importar"""
    from database import engine, SessionLocal, Base, get_db
    assert engine is not None
    assert SessionLocal is not None
    assert Base is not None
    assert get_db is not None

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
