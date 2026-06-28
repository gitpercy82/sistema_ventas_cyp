from flask_appbuilder import Model
from sqlalchemy import Column, Integer, String, DateTime, Numeric, ForeignKey, Text, Enum
from sqlalchemy.orm import relationship  # ← VERIFICAR QUE ESTÉ
from datetime import datetime
import enum


class CategoriaProducto(Model):
    __tablename__ = 'categoria_productos'
    
    id = Column(Integer, primary_key=True)
    nombre_categoria = Column(String(100), unique=True, nullable=False)
    descripcion = Column(String(255))
    categoria_padre_id = Column(Integer, ForeignKey('categoria_productos.id'))
    estado = Column(String(20), default='activo')
    
    categoria_padre = relationship('CategoriaProducto', remote_side=[id])
    productos = relationship('Producto', back_populates='categoria')


class Producto(Model):
    __tablename__ = 'productos'
    
    id = Column(Integer, primary_key=True)
    codigo_producto = Column(String(50), unique=True, nullable=False)
    nombre_producto = Column(String(200), nullable=False)
    descripcion = Column(Text)
    id_categoria = Column(Integer, ForeignKey('categoria_productos.id'))
    unidad_medida = Column(String(30), nullable=False)
    precio_venta = Column(Numeric(12, 2), nullable=False)
    precio_mayorista = Column(Numeric(12, 2))
    impuesto_aplicable = Column(Numeric(5, 2), default=13.00)
    estado = Column(String(20), default='activo')
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    
    categoria = relationship('CategoriaProducto', back_populates='productos')
    inventarios = relationship('Inventario', back_populates='producto')
    
    # NUEVA RELACIÓN con producto_proveedor
    proveedores_rel = relationship('ProductoProveedor', back_populates='producto')
    
    def __repr__(self):
        return f"{self.codigo_producto} - {self.nombre_producto}"