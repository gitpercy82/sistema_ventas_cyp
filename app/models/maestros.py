from app import db
from sqlalchemy import Column, Integer, String, DateTime, Enum, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from flask_appbuilder import Model
from datetime import datetime

class Cliente(Model):
    __tablename__ = 'clientes'
    id_cliente = Column(Integer, primary_key=True, autoincrement=True)
    tipo_cliente = Column(Enum('natural', 'juridico'), nullable=False)
    nombres_razon_social = Column(String(200), nullable=False)
    documento = Column(String(20), unique=True, nullable=False)
    correo = Column(String(100), unique=True)
    telefono_principal = Column(String(20), nullable=False)
    telefono_secundario = Column(String(20))
    direccion = Column(String(255))
    ciudad = Column(String(80))
    departamento = Column(String(80))
    pais = Column(String(50), default='Bolivia')
    limite_credito = Column(Numeric(12,2), default=0.00)
    estado = Column(Enum('activo', 'inactivo'), default='activo')
    fecha_registro = Column(DateTime, default=datetime.utcnow)
    
    cotizaciones = relationship('Cotizacion', back_populates='cliente')
    ventas = relationship('Venta', back_populates='cliente')
    
    def __repr__(self):
        return self.nombres_razon_social

class Proveedor(Model):
    __tablename__ = 'proveedores'
    id_proveedor = Column(Integer, primary_key=True, autoincrement=True)
    razon_social = Column(String(200), nullable=False)
    nit = Column(String(20), unique=True, nullable=False)
    nombre_contacto = Column(String(100))
    cargo_contacto = Column(String(50))
    correo = Column(String(100), unique=True)
    telefono = Column(String(20), nullable=False)
    celular = Column(String(20))
    direccion = Column(String(255))
    ciudad = Column(String(80))
    departamento = Column(String(80))
    pais = Column(String(50), default='Bolivia')
    condiciones_pago = Column(String(100))
    plazo_entrega = Column(Integer)
    estado = Column(Enum('activo', 'inactivo'), default='activo')
    fecha_registro = Column(DateTime, default=datetime.utcnow)
    
    pedidos = relationship('Pedido', back_populates='proveedor')
    
    def __repr__(self):
        return self.razon_social

class CategoriaProducto(Model):
    __tablename__ = 'categoria_productos'
    id_categoria = Column(Integer, primary_key=True, autoincrement=True)
    nombre_categoria = Column(String(100), unique=True, nullable=False)
    descripcion = Column(String(255))
    categoria_padre = Column(Integer, ForeignKey('categoria_productos.id_categoria'))
    estado = Column(Enum('activo', 'inactivo'), default='activo')
    
    productos = relationship('Producto', back_populates='categoria')
    
    def __repr__(self):
        return self.nombre_categoria

class Almacen(Model):
    __tablename__ = 'almacenes'
    id_almacen = Column(Integer, primary_key=True, autoincrement=True)
    nombre_almacen = Column(String(100), unique=True, nullable=False)
    ubicacion = Column(String(255))
    responsable = Column(String(100))
    estado = Column(Enum('activo', 'inactivo'), default='activo')
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    
    inventarios = relationship('Inventario', back_populates='almacen')
    ventas = relationship('Venta', back_populates='almacen')
    
    def __repr__(self):
        return self.nombre_almacen