from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from crud import ProductoCRUD
from schemas import ProductoCreate, ProductoUpdate, ProductoResponse, ProductoList

router = APIRouter()

@router.post("/", response_model=ProductoResponse, status_code=status.HTTP_201_CREATED)
def create_producto(producto: ProductoCreate, db: Session = Depends(get_db)):
    """
    Crear un nuevo producto
    
    - **nombre**: Nombre del producto (máximo 150 caracteres)
    - **sku**: SKU único del producto
    - **categoria**: Categoría del producto (Pan, Pastelería, Bebidas, Otros)
    - **precio_unitario**: Precio unitario (debe ser mayor a 0)
    - **stock**: Cantidad en stock (debe ser mayor o igual a 0)
    - **disponible**: Si el producto está disponible (por defecto True)
    """
    # Verificar si el SKU ya existe
    if ProductoCRUD.check_sku_exists(db, producto.sku):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"El SKU '{producto.sku}' ya existe"
        )
    
    try:
        db_producto = ProductoCRUD.create_producto(db, producto)
        return db_producto
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al crear el producto: {str(e)}"
        )

@router.get("/", response_model=ProductoList)
def get_productos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Obtener lista de productos con paginación
    
    - **skip**: Número de productos a omitir (para paginación)
    - **limit**: Número máximo de productos a retornar
    """
    try:
        productos = ProductoCRUD.get_productos(db, skip=skip, limit=limit)
        total = ProductoCRUD.get_productos_count(db)
        return ProductoList(productos=productos, total=total)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al obtener los productos: {str(e)}"
        )

@router.get("/{producto_id}", response_model=ProductoResponse)
def get_producto(producto_id: int, db: Session = Depends(get_db)):
    """
    Obtener un producto por ID
    
    - **producto_id**: ID del producto a consultar
    """
    db_producto = ProductoCRUD.get_producto(db, producto_id)
    if not db_producto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Producto con ID {producto_id} no encontrado"
        )
    return db_producto

@router.put("/{producto_id}", response_model=ProductoResponse)
def update_producto(producto_id: int, producto_update: ProductoUpdate, db: Session = Depends(get_db)):
    """
    Actualizar un producto existente
    
    - **producto_id**: ID del producto a actualizar
    - **producto_update**: Datos a actualizar (todos los campos son opcionales)
    """
    # Verificar si el producto existe
    db_producto = ProductoCRUD.get_producto(db, producto_id)
    if not db_producto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Producto con ID {producto_id} no encontrado"
        )
    
    # Si se está actualizando el SKU, verificar que no exista
    if producto_update.sku and producto_update.sku != db_producto.sku:
        if ProductoCRUD.check_sku_exists(db, producto_update.sku, exclude_id=producto_id):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"El SKU '{producto_update.sku}' ya existe"
            )
    
    try:
        updated_producto = ProductoCRUD.update_producto(db, producto_id, producto_update)
        return updated_producto
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al actualizar el producto: {str(e)}"
        )

@router.delete("/{producto_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_producto(producto_id: int, db: Session = Depends(get_db)):
    """
    Eliminar un producto
    
    - **producto_id**: ID del producto a eliminar
    """
    success = ProductoCRUD.delete_producto(db, producto_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Producto con ID {producto_id} no encontrado"
        )
    return None
