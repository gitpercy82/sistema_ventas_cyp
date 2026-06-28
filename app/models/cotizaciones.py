from flask_appbuilder import Model
from sqlalchemy import Column, Integer, String, DateTime, Date, Numeric, ForeignKey, Text, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum


class EstadoCotizacion(enum.Enum):
    vigente = "Vigente"
    aprobada = "Aprobada"
    vencida = "Vencida"
    rechazada = "Rechazada"
    convertida = "Convertida"


class Cotizacion(Model):
    __tablename__ = 'cotizacion'
    
    id = Column(Integer, primary_key=True)
    codigo_cotizacion = Column(String(30), unique=True, nullable=False)
    id_cliente = Column(Integer, ForeignKey('clientes.id'), nullable=False)
    id_usuario = Column(Integer, ForeignKey('ab_user.id'), nullable=False)
    fecha_emision = Column(DateTime, default=datetime.utcnow)
    fecha_vencimiento = Column(Date, nullable=False)
    validez_dias = Column(Integer, nullable=False)
    subtotal = Column(Numeric(12, 2), default=0.00)
    impuesto = Column(Numeric(12, 2), default=0.00)
    descuento = Column(Numeric(12, 2), default=0.00)
    total_estimado = Column(Numeric(12, 2), default=0.00)
    estado = Column(Enum(EstadoCotizacion, native_enum=False), default=EstadoCotizacion.vigente)
    observaciones = Column(Text)
    
    cliente = relationship('Cliente', back_populates='cotizaciones')
    detalles = relationship('DetalleCotizacion', back_populates='cotizacion', cascade="all, delete-orphan")
    
    def __repr__(self):
        return self.codigo_cotizacion


class DetalleCotizacion(Model):
    __tablename__ = 'detalle_cotizaciones'
    
    id = Column(Integer, primary_key=True)
    id_cotizacion = Column(Integer, ForeignKey('cotizacion.id'), nullable=False)
    id_producto = Column(Integer, ForeignKey('productos.id'), nullable=False)
    cantidad = Column(Numeric(12, 3), nullable=False)
    precio_unitario = Column(Numeric(12, 2), nullable=False)
    descuento_item = Column(Numeric(12, 2), default=0.00)
    subtotal_item = Column(Numeric(12, 2), nullable=False)
    
    cotizacion = relationship('Cotizacion', back_populates='detalles')
    producto = relationship('Producto')