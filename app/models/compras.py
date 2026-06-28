from flask_appbuilder import Model
from sqlalchemy import Column, Integer, String, DateTime, Date, Numeric, ForeignKey, Enum, Text
from sqlalchemy.orm import relationship
from datetime import datetime
import enum


class EstadoPedido(enum.Enum):
    pendiente = "Pendiente"
    aprobado = "Aprobado"
    recibido = "Recibido"
    parcial = "Parcial"
    anulado = "Anulado"


class Pedido(Model):
    __tablename__ = 'pedidos'
    
    id = Column(Integer, primary_key=True)
    codigo_pedido = Column(String(30), unique=True, nullable=False)
    id_usuario = Column(Integer, ForeignKey('ab_user.id'), nullable=False)
    id_proveedor = Column(Integer, ForeignKey('proveedores.id'), nullable=False)
    fecha_pedido = Column(DateTime, default=datetime.utcnow)
    fecha_entrega_estimada = Column(Date)
    condiciones_pago = Column(String(100))
    subtotal = Column(Numeric(12, 2), default=0.00)
    impuesto = Column(Numeric(12, 2), default=0.00)
    total_pedido = Column(Numeric(12, 2), default=0.00)
    estado = Column(Enum(EstadoPedido, native_enum=False), default=EstadoPedido.pendiente)
    observaciones = Column(Text)
    
    proveedor = relationship('Proveedor')
    detalles = relationship('DetallePedido', back_populates='pedido', cascade="all, delete-orphan")
    
    def __repr__(self):
        return self.codigo_pedido


class DetallePedido(Model):
    __tablename__ = 'detalle_pedidos'
    
    id = Column(Integer, primary_key=True)
    id_pedido = Column(Integer, ForeignKey('pedidos.id'), nullable=False)
    id_producto = Column(Integer, ForeignKey('productos.id'), nullable=False)
    cantidad = Column(Numeric(12, 3), nullable=False)
    precio_compra_unitario = Column(Numeric(12, 2), nullable=False)
    subtotal_item = Column(Numeric(12, 2), nullable=False)
    cantidad_recibida = Column(Numeric(12, 3), default=0)
    
    pedido = relationship('Pedido', back_populates='detalles')
    producto = relationship('Producto')