from flask_appbuilder import Model
from sqlalchemy import Column, Integer, String, DateTime, Numeric, ForeignKey, Text, Enum
from sqlalchemy.orm import relationship  # ← ESTE IMPORT FALTABA
from datetime import datetime
import enum


class TipoPago(enum.Enum):
    cobro = "Cobro"
    pago = "Pago"


class MetodoPago(enum.Enum):
    efectivo = "Efectivo"
    tarjeta = "Tarjeta"
    transferencia = "Transferencia"
    cheque = "Cheque"


class EstadoPago(enum.Enum):
    registrado = "Registrado"
    anulado = "Anulado"


class Pago(Model):
    __tablename__ = 'pagos'
    
    id = Column(Integer, primary_key=True)
    id_venta = Column(Integer, ForeignKey('ventas.id'), nullable=True)
    id_pedido = Column(Integer, ForeignKey('pedidos.id'), nullable=True)
    id_cliente = Column(Integer, ForeignKey('clientes.id'), nullable=True)
    id_proveedor = Column(Integer, ForeignKey('proveedores.id'), nullable=True)
    tipo_pago = Column(Enum(TipoPago, native_enum=False), nullable=False)
    monto = Column(Numeric(12, 2), nullable=False)
    metodo_pago = Column(Enum(MetodoPago, native_enum=False), nullable=False)
    fecha_pago = Column(DateTime, default=datetime.utcnow)
    estado = Column(Enum(EstadoPago, native_enum=False), default=EstadoPago.registrado)
    observaciones = Column(Text)
    
    venta = relationship('Venta')
    pedido = relationship('Pedido')
    cliente = relationship('Cliente')
    proveedor = relationship('Proveedor')
    
    def __repr__(self):
        return f"{self.tipo_pago.value} - Bs {self.monto}"