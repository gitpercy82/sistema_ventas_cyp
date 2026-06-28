from flask_appbuilder import Model
from flask_appbuilder.security.sqla.models import User
from sqlalchemy import Column, Integer, String, DateTime, Date, Numeric, ForeignKey, Text, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum


class FormaPago(enum.Enum):
    contado = "Contado"
    credito = "Crédito"
    tarjeta = "Tarjeta"
    transferencia = "Transferencia"
    mixto = "Mixto"


class EstadoVenta(enum.Enum):
    pendiente = "Pendiente"
    pagada = "Pagada"
    parcial = "Parcial"
    anulada = "Anulada"
    devuelta = "Devuelta"


class Venta(Model):
    __tablename__ = 'ventas'
    
    id = Column(Integer, primary_key=True)
    codigo_venta = Column(String(30), unique=True, nullable=False)
    id_cliente = Column(Integer, ForeignKey('clientes.id'), nullable=False)
    id_usuario = Column(Integer, ForeignKey('ab_user.id'), nullable=False)
    id_cotizacion = Column(Integer, ForeignKey('cotizacion.id'), nullable=True)
    id_almacen = Column(Integer, ForeignKey('almacenes.id'), nullable=False)
    fecha_venta = Column(DateTime, default=datetime.utcnow)
    forma_pago = Column(Enum(FormaPago, native_enum=False), nullable=False)
    plazo_credito = Column(Integer)
    subtotal = Column(Numeric(12, 2), nullable=False)
    impuesto = Column(Numeric(12, 2), nullable=False)
    descuento = Column(Numeric(12, 2), default=0.00)
    total_final = Column(Numeric(12, 2), nullable=False)
    estado = Column(Enum(EstadoVenta, native_enum=False), default=EstadoVenta.pendiente)
    observaciones = Column(Text)
    
    cliente = relationship('Cliente', back_populates='ventas')
    usuario = relationship(User, foreign_keys=[id_usuario])
    detalles = relationship('DetalleVenta', back_populates='venta', cascade="all, delete-orphan")
    factura = relationship('Factura', uselist=False, back_populates='venta')
    
    def __repr__(self):
        return self.codigo_venta


class DetalleVenta(Model):
    __tablename__ = 'detalle_ventas'
    
    id = Column(Integer, primary_key=True)
    id_venta = Column(Integer, ForeignKey('ventas.id'), nullable=False)
    id_producto = Column(Integer, ForeignKey('productos.id'), nullable=False)
    cantidad = Column(Numeric(12, 3), nullable=False)
    precio_unitario = Column(Numeric(12, 2), nullable=False)
    descuento_item = Column(Numeric(12, 2), default=0.00)
    subtotal_item = Column(Numeric(12, 2), nullable=False)
    lote = Column(String(50))
    fecha_vencimiento = Column(Date)
    
    venta = relationship('Venta', back_populates='detalles')
    producto = relationship('Producto')


class Factura(Model):
    __tablename__ = 'facturas'
    
    id = Column(Integer, primary_key=True)
    numero_factura = Column(String(30), unique=True, nullable=False)
    id_venta = Column(Integer, ForeignKey('ventas.id'), unique=True)
    fecha_emision = Column(DateTime, default=datetime.utcnow)
    fecha_vencimiento = Column(Date)
    nit_cliente = Column(String(20), nullable=False)
    razon_social_cliente = Column(String(200), nullable=False)
    codigo_control = Column(String(50))
    subtotal = Column(Numeric(12, 2), nullable=False)
    iva = Column(Numeric(12, 2), nullable=False)
    total_factura = Column(Numeric(12, 2), nullable=False)
    estado = Column(String(20), default='emitida')
    observaciones = Column(Text)
    
    venta = relationship('Venta', back_populates='factura')
    
    def __repr__(self):
        return self.numero_factura