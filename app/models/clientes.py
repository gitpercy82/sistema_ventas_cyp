from flask_appbuilder import Model
from sqlalchemy import Column, Integer, String, DateTime, Numeric, Enum, Text
from sqlalchemy.orm import relationship
from datetime import datetime  # ← ESTE IMPORT FALTABA
import enum


class TipoCliente(enum.Enum):
    natural = "Natural"
    juridico = "Jurídico"


class Cliente(Model):
    __tablename__ = 'clientes'
    
    id = Column(Integer, primary_key=True)
    tipo_cliente = Column(Enum(TipoCliente, native_enum=False), nullable=False)
    nombres_razon_social = Column(String(200), nullable=False)
    documento = Column(String(20), unique=True, nullable=False)
    correo = Column(String(100), unique=True)
    telefono_principal = Column(String(20), nullable=False)
    telefono_secundario = Column(String(20))
    direccion = Column(String(255))
    ciudad = Column(String(80))
    departamento = Column(String(80))
    pais = Column(String(50), default='Bolivia')
    limite_credito = Column(Numeric(12, 2), default=0.00)
    estado = Column(String(20), default='activo')
    fecha_registro = Column(DateTime, default=datetime.utcnow)  # ← Ahora SÍ funciona
    
    # Relaciones
    ventas = relationship('Venta', back_populates='cliente')
    cotizaciones = relationship('Cotizacion', back_populates='cliente')
    
    def __repr__(self):
        return self.nombres_razon_social