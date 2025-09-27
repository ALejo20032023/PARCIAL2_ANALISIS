from sqlalchemy.orm import Session
from sqlalchemy import and_
from typing import List, Optional
from models import Producto
from schemas import ProductoCreate, ProductoUpdate

class ProductoCRUD:
    
    @staticmethod
    def create_producto(db: Session, producto: ProductoCreate) -> Producto:
        """Crear un nuevo producto"""
        db_producto = Producto(
            nombre=producto.nombre,
            sku=producto.sku,
            categoria=producto.categoria.value,
            precio_unitario=producto.precio_unitario,
            stock=producto.stock,
            disponible=producto.disponible
        )
        db.add(db_producto)
        db.commit()
        db.refresh(db_producto)
        return db_producto
    
    @staticmethod
    def get_producto(db: Session, producto_id: int) -> Optional[Producto]:
        """Obtener un producto por ID"""
        return db.query(Producto).filter(Producto.id == producto_id).first()
    
    @staticmethod
    def get_producto_by_sku(db: Session, sku: str) -> Optional[Producto]:
        """Obtener un producto por SKU"""
        return db.query(Producto).filter(Producto.sku == sku).first()
    
    @staticmethod
    def get_productos(db: Session, skip: int = 0, limit: int = 100) -> List[Producto]:
        """Obtener lista de productos con paginación"""
        return db.query(Producto).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_productos_count(db: Session) -> int:
        """Obtener el total de productos"""
        return db.query(Producto).count()
    
    @staticmethod
    def update_producto(db: Session, producto_id: int, producto_update: ProductoUpdate) -> Optional[Producto]:
        """Actualizar un producto"""
        db_producto = db.query(Producto).filter(Producto.id == producto_id).first()
        if not db_producto:
            return None
        
        update_data = producto_update.dict(exclude_unset=True)
        
        # Convertir categoria a string si existe
        if 'categoria' in update_data:
            update_data['categoria'] = update_data['categoria'].value
        
        for field, value in update_data.items():
            setattr(db_producto, field, value)
        
        db.commit()
        db.refresh(db_producto)
        return db_producto
    
    @staticmethod
    def delete_producto(db: Session, producto_id: int) -> bool:
        """Eliminar un producto"""
        db_producto = db.query(Producto).filter(Producto.id == producto_id).first()
        if not db_producto:
            return False
        
        db.delete(db_producto)
        db.commit()
        return True
    
    @staticmethod
    def check_sku_exists(db: Session, sku: str, exclude_id: Optional[int] = None) -> bool:
        """Verificar si un SKU ya existe (para validaciones)"""
        query = db.query(Producto).filter(Producto.sku == sku)
        if exclude_id:
            query = query.filter(Producto.id != exclude_id)
        return query.first() is not None
