from flask_appbuilder import Model
from sqlalchemy import Column, Integer, String, DateTime, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime


class Almacen(Model):
    __tablename__ = 'almacenes'
    
    id = Column(Integer, primary_key=True)
    nombre_almacen = Column(String(100), unique=True, nullable=False)
    ubicacion = Column(String(255))
    responsable = Column(String(100))
    estado = Column(String(20), default='activo')
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    
    inventarios = relationship('Inventario', back_populates='almacen')
    
    def __repr__(self):
        return self.nombre_almacen


class Inventario(Model):
    __tablename__ = 'inventario'
    
    id = Column(Integer, primary_key=True)
    id_producto = Column(Integer, ForeignKey('productos.id'), nullable=False)
    id_almacen = Column(Integer, ForeignKey('almacenes.id'), nullable=False)
    cantidad_actual = Column(Numeric(12, 3), nullable=False, default=0)
    stock_minimo = Column(Numeric(12, 3), nullable=False, default=0)
    stock_maximo = Column(Numeric(12, 3), nullable=False, default=0)
    punto_reorden = Column(Numeric(12, 3))
    costo_promedio = Column(Numeric(12, 2))
    ultima_entrada = Column(DateTime)
    ultima_salida = Column(DateTime)
    ultima_actualizacion = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    producto = relationship('Producto', back_populates='inventarios')
    almacen = relationship('Almacen', back_populates='inventarios')
    
    def __repr__(self):
        return f"{self.producto} - {self.almacen}: {self.cantidad_actual}"