from flask_appbuilder import Model
from sqlalchemy import Column, Integer, String, DateTime, Enum
from sqlalchemy.orm import relationship  # ← AGREGAR ESTA LÍNEA
from datetime import datetime


class Proveedor(Model):
    __tablename__ = 'proveedores'
    
    id = Column(Integer, primary_key=True)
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
    estado = Column(String(20), default='activo')
    fecha_registro = Column(DateTime, default=datetime.utcnow)
    
    # Relación con producto_proveedor
    productos_rel = relationship('ProductoProveedor', back_populates='proveedor')
    
    def __repr__(self):
        return self.razon_social