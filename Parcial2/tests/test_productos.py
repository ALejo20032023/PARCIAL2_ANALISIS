import pytest
from fastapi.testclient import TestClient
from decimal import Decimal

class TestProductosAPI:
    
    def test_create_producto_success(self, client: TestClient, sample_producto_data):
        """Test crear producto exitosamente"""
        response = client.post("/api/v1/productos/", json=sample_producto_data)
        assert response.status_code == 201
        data = response.json()
        assert data["nombre"] == sample_producto_data["nombre"]
        assert data["sku"] == sample_producto_data["sku"]
        assert data["categoria"] == sample_producto_data["categoria"]
        assert float(data["precio_unitario"]) == sample_producto_data["precio_unitario"]
        assert data["stock"] == sample_producto_data["stock"]
        assert data["disponible"] == sample_producto_data["disponible"]
        assert "id" in data
        assert "fecha_registro" in data
        assert "fecha_actualizacion" in data
    
    def test_create_producto_duplicate_sku(self, client: TestClient, sample_producto_data):
        """Test crear producto con SKU duplicado"""
        # Crear primer producto
        client.post("/api/v1/productos/", json=sample_producto_data)
        
        # Intentar crear segundo producto con mismo SKU
        response = client.post("/api/v1/productos/", json=sample_producto_data)
        assert response.status_code == 400
        assert "ya existe" in response.json()["detail"]
    
    def test_create_producto_invalid_data(self, client: TestClient):
        """Test crear producto con datos inválidos"""
        invalid_data = {
            "nombre": "",  # Nombre vacío
            "sku": "PAN-0001",
            "categoria": "Pan",
            "precio_unitario": -1,  # Precio negativo
            "stock": -5,  # Stock negativo
            "disponible": True
        }
        response = client.post("/api/v1/productos/", json=invalid_data)
        assert response.status_code == 422  # Validation error
    
    def test_get_productos_empty(self, client: TestClient):
        """Test obtener lista de productos vacía"""
        response = client.get("/api/v1/productos/")
        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 0
        assert len(data["productos"]) == 0
    
    def test_get_productos_with_data(self, client: TestClient, sample_producto_data, sample_producto_data_2):
        """Test obtener lista de productos con datos"""
        # Crear productos
        client.post("/api/v1/productos/", json=sample_producto_data)
        client.post("/api/v1/productos/", json=sample_producto_data_2)
        
        response = client.get("/api/v1/productos/")
        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 2
        assert len(data["productos"]) == 2
    
    def test_get_producto_by_id_success(self, client: TestClient, sample_producto_data):
        """Test obtener producto por ID exitosamente"""
        # Crear producto
        create_response = client.post("/api/v1/productos/", json=sample_producto_data)
        producto_id = create_response.json()["id"]
        
        # Obtener producto por ID
        response = client.get(f"/api/v1/productos/{producto_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == producto_id
        assert data["nombre"] == sample_producto_data["nombre"]
    
    def test_get_producto_by_id_not_found(self, client: TestClient):
        """Test obtener producto por ID inexistente"""
        response = client.get("/api/v1/productos/999")
        assert response.status_code == 404
        assert "no encontrado" in response.json()["detail"]
    
    def test_update_producto_success(self, client: TestClient, sample_producto_data):
        """Test actualizar producto exitosamente"""
        # Crear producto
        create_response = client.post("/api/v1/productos/", json=sample_producto_data)
        producto_id = create_response.json()["id"]
        
        # Actualizar producto
        update_data = {
            "nombre": "Pan Francés Actualizado",
            "precio_unitario": 1.50,
            "stock": 150
        }
        response = client.put(f"/api/v1/productos/{producto_id}", json=update_data)
        assert response.status_code == 200
        data = response.json()
        assert data["nombre"] == update_data["nombre"]
        assert float(data["precio_unitario"]) == update_data["precio_unitario"]
        assert data["stock"] == update_data["stock"]
    
    def test_update_producto_not_found(self, client: TestClient):
        """Test actualizar producto inexistente"""
        update_data = {"nombre": "Producto Actualizado"}
        response = client.put("/api/v1/productos/999", json=update_data)
        assert response.status_code == 404
        assert "no encontrado" in response.json()["detail"]
    
    def test_update_producto_duplicate_sku(self, client: TestClient, sample_producto_data, sample_producto_data_2):
        """Test actualizar producto con SKU duplicado"""
        # Crear dos productos
        create_response_1 = client.post("/api/v1/productos/", json=sample_producto_data)
        create_response_2 = client.post("/api/v1/productos/", json=sample_producto_data_2)
        
        producto_id_2 = create_response_2.json()["id"]
        
        # Intentar actualizar el segundo producto con el SKU del primero
        update_data = {"sku": sample_producto_data["sku"]}
        response = client.put(f"/api/v1/productos/{producto_id_2}", json=update_data)
        assert response.status_code == 400
        assert "ya existe" in response.json()["detail"]
    
    def test_delete_producto_success(self, client: TestClient, sample_producto_data):
        """Test eliminar producto exitosamente"""
        # Crear producto
        create_response = client.post("/api/v1/productos/", json=sample_producto_data)
        producto_id = create_response.json()["id"]
        
        # Eliminar producto
        response = client.delete(f"/api/v1/productos/{producto_id}")
        assert response.status_code == 204
        
        # Verificar que el producto fue eliminado
        get_response = client.get(f"/api/v1/productos/{producto_id}")
        assert get_response.status_code == 404
    
    def test_delete_producto_not_found(self, client: TestClient):
        """Test eliminar producto inexistente"""
        response = client.delete("/api/v1/productos/999")
        assert response.status_code == 404
        assert "no encontrado" in response.json()["detail"]
    
    def test_producto_validation_categories(self, client: TestClient):
        """Test validación de categorías"""
        valid_categories = ["Pan", "Pastelería", "Bebidas", "Otros"]
        
        for category in valid_categories:
            data = {
                "nombre": f"Producto {category}",
                "sku": f"TEST-{category.upper()}",
                "categoria": category,
                "precio_unitario": 1.0,
                "stock": 10,
                "disponible": True
            }
            response = client.post("/api/v1/productos/", json=data)
            assert response.status_code == 201
    
    def test_producto_validation_invalid_category(self, client: TestClient):
        """Test validación de categoría inválida"""
        data = {
            "nombre": "Producto Test",
            "sku": "TEST-INVALID",
            "categoria": "Categoría Inválida",
            "precio_unitario": 1.0,
            "stock": 10,
            "disponible": True
        }
        response = client.post("/api/v1/productos/", json=data)
        assert response.status_code == 422  # Validation error
    
    def test_root_endpoint(self, client: TestClient):
        """Test endpoint raíz"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data
        assert "docs" in data
    
    def test_health_endpoint(self, client: TestClient):
        """Test endpoint de salud"""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
