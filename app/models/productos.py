from app import db
from sqlalchemy import Column, Integer, String, DateTime, Enum, Numeric, ForeignKey, Boolean, UniqueConstraint
from sqlalchemy.orm import relationship
from flask_appbuilder import Model
from datetime import datetime

class Producto(Model):
    __tablename__ = 'productos'
    id_producto = Column(Integer, primary_key=True, autoincrement=True)
    codigo_producto = Column(String(50), unique=True, nullable=False)
    nombre_producto = Column(String(200), nullable=False)
    descripcion = Column(String(500))
    id_categoria = Column(Integer, ForeignKey('categoria_productos.id_categoria'))
    unidad_medida = Column(String(30), nullable=False)
    precio_venta = Column(Numeric(12,2), nullable=False)
    precio_mayorista = Column(Numeric(12,2))
    impuesto_aplicable = Column(Numeric(5,2), default=13.00)
    estado = Column(Enum('activo', 'descontinuado', 'sin_stock'), default='activo')
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    
    categoria = relationship('CategoriaProducto', back_populates='productos')
    proveedores = relationship('ProductoProveedor', back_populates='producto')
    inventarios = relationship('Inventario', back_populates='producto')
    
    def __repr__(self):
        return self.nombre_producto

class ProductoProveedor(Model):
    __tablename__ = 'producto_proveedor'
    id_producto_proveedor = Column(Integer, primary_key=True, autoincrement=True)
    id_producto = Column(Integer, ForeignKey('productos.id_producto'))
    id_proveedor = Column(Integer, ForeignKey('proveedores.id_proveedor'))
    precio_compra = Column(Numeric(12,2), nullable=False)
    plazo_entrega = Column(Integer)
    preferido = Column(Boolean, default=False)
    estado = Column(Enum('activo', 'inactivo'), default='activo')
    fecha_registro = Column(DateTime, default=datetime.utcnow)
    
    producto = relationship('Producto', back_populates='proveedores')
    proveedor = relationship('Proveedor')
    
    __table_args__ = (UniqueConstraint('id_producto', 'id_proveedor'),)

class Inventario(Model):
    __tablename__ = 'inventario'
    id_inventario = Column(Integer, primary_key=True, autoincrement=True)
    id_producto = Column(Integer, ForeignKey('productos.id_producto'))
    id_almacen = Column(Integer, ForeignKey('almacenes.id_almacen'))
    cantidad_actual = Column(Numeric(12,3), default=0, nullable=False)
    stock_minimo = Column(Numeric(12,3), default=0, nullable=False)
    stock_maximo = Column(Numeric(12,3), default=0, nullable=False)
    punto_reorden = Column(Numeric(12,3))
    costo_promedio = Column(Numeric(12,2))
    ultima_entrada = Column(DateTime)
    ultima_salida = Column(DateTime)
    ultima_actualizacion = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    producto = relationship('Producto', back_populates='inventarios')
    almacen = relationship('Almacen', back_populates='inventarios')
    
    __table_args__ = (UniqueConstraint('id_producto', 'id_almacen'),)