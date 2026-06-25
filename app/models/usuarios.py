from app import db
from sqlalchemy import Column, Integer, String, DateTime, Enum, ForeignKey
from sqlalchemy.orm import relationship
from flask_appbuilder import Model
from datetime import datetime

class Rol(Model):
    __tablename__ = 'roles'
    id_rol = Column(Integer, primary_key=True, autoincrement=True)
    nombre_rol = Column(String(50), unique=True, nullable=False)
    descripcion = Column(String(255))
    nivel_acceso = Column(Integer)
    estado = Column(Enum('activo', 'inactivo'), default='activo')
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    
    usuarios = relationship('Usuario', back_populates='rol')
    
    def __repr__(self):
        return self.nombre_rol

class Usuario(Model):
    __tablename__ = 'usuario'
    id_usuario = Column(Integer, primary_key=True, autoincrement=True)
    id_rol = Column(Integer, ForeignKey('roles.id_rol'))
    nombres = Column(String(100), nullable=False)
    apellidos = Column(String(100), nullable=False)
    documento_identidad = Column(String(20), unique=True)
    correo_electronico = Column(String(100), unique=True, nullable=False)
    contraseña = Column(String(255), nullable=False)
    telefono = Column(String(20))
    direccion = Column(String(255))
    estado = Column(Enum('activo', 'inactivo', 'bloqueado'), default='activo')
    ultimo_acceso = Column(DateTime, nullable=True)
    fecha_registro = Column(DateTime, default=datetime.utcnow)
    
    rol = relationship('Rol', back_populates='usuarios')
    pedidos = relationship('Pedido', back_populates='usuario')
    cotizaciones = relationship('Cotizacion', back_populates='usuario')
    ventas = relationship('Venta', back_populates='usuario')
    
    bitacoras = relationship('Bitacora', back_populates='usuario')

    def __repr__(self):
        return f"{self.nombres} {self.apellidos}"