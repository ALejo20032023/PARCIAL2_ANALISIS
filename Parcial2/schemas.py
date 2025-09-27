from pydantic import BaseModel, Field, validator
from typing import Optional, List
from decimal import Decimal
from datetime import datetime
from enum import Enum

class CategoriaEnum(str, Enum):
    PAN = "Pan"
    PASTELERIA = "Pastelería"
    BEBIDAS = "Bebidas"
    OTROS = "Otros"

class ProductoBase(BaseModel):
    nombre: str = Field(..., max_length=150, description="Nombre del producto")
    sku: str = Field(..., description="SKU único del producto")
    categoria: CategoriaEnum = Field(..., description="Categoría del producto")
    precio_unitario: Decimal = Field(..., gt=0, description="Precio unitario mayor a 0")
    stock: int = Field(..., ge=0, description="Stock disponible (mayor o igual a 0)")
    disponible: bool = Field(True, description="Si el producto está disponible")

    @validator('sku')
    def validate_sku(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('El SKU no puede estar vacío')
        return v.strip()

    @validator('nombre')
    def validate_nombre(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('El nombre no puede estar vacío')
        return v.strip()

class ProductoCreate(ProductoBase):
    pass

class ProductoUpdate(BaseModel):
    nombre: Optional[str] = Field(None, max_length=150)
    sku: Optional[str] = None
    categoria: Optional[CategoriaEnum] = None
    precio_unitario: Optional[Decimal] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)
    disponible: Optional[bool] = None

    @validator('sku')
    def validate_sku(cls, v):
        if v is not None and (not v or len(v.strip()) == 0):
            raise ValueError('El SKU no puede estar vacío')
        return v.strip() if v else v

    @validator('nombre')
    def validate_nombre(cls, v):
        if v is not None and (not v or len(v.strip()) == 0):
            raise ValueError('El nombre no puede estar vacío')
        return v.strip() if v else v

class ProductoResponse(ProductoBase):
    id: int
    fecha_registro: datetime
    fecha_actualizacion: datetime

    class Config:
        from_attributes = True

class ProductoList(BaseModel):
    productos: List[ProductoResponse]
    total: int
