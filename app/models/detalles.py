from app import db
from sqlalchemy import Column, Integer, String, DateTime, Enum, Numeric, ForeignKey, Date
from sqlalchemy.orm import relationship
from flask_appbuilder import Model

class DetallePedido(Model):
    __tablename__ = 'detalle_pedidos'
    id_detalle_pedido = Column(Integer, primary_key=True, autoincrement=True)
    id_pedido = Column(Integer, ForeignKey('pedidos.id_pedido'))
    id_producto = Column(Integer, ForeignKey('productos.id_producto'))
    cantidad = Column(Numeric(12,3), nullable=False)
    precio_compra_unitario = Column(Numeric(12,2), nullable=False)
    subtotal_item = Column(Numeric(12,2), nullable=False)
    cantidad_recibida = Column(Numeric(12,3), default=0)
    estado = Column(Enum('pendiente', 'recibido', 'anulado'), default='pendiente')
    
    pedido = relationship('Pedido', back_populates='detalles')
    producto = relationship('Producto')

class DetalleCotizacion(Model):
    __tablename__ = 'detalle_cotizaciones'
    id_detalle_cotizacion = Column(Integer, primary_key=True, autoincrement=True)
    id_cotizacion = Column(Integer, ForeignKey('cotizacion.id_cotizacion'))
    id_producto = Column(Integer, ForeignKey('productos.id_producto'))
    cantidad = Column(Numeric(12,3), nullable=False)
    precio_unitario = Column(Numeric(12,2), nullable=False)
    descuento_item = Column(Numeric(12,2), default=0.00)
    subtotal_item = Column(Numeric(12,2), nullable=False)
    
    cotizacion = relationship('Cotizacion', back_populates='detalles')
    producto = relationship('Producto')

class DetalleVenta(Model):
    __tablename__ = 'detalle_ventas'
    id_detalle_venta = Column(Integer, primary_key=True, autoincrement=True)
    id_venta = Column(Integer, ForeignKey('ventas.id_venta'))
    id_producto = Column(Integer, ForeignKey('productos.id_producto'))
    cantidad = Column(Numeric(12,3), nullable=False)
    precio_unitario = Column(Numeric(12,2), nullable=False)
    descuento_item = Column(Numeric(12,2), default=0.00)
    subtotal_item = Column(Numeric(12,2), nullable=False)
    lote = Column(String(50))
    fecha_vencimiento = Column(Date)
    
    venta = relationship('Venta', back_populates='detalles')
    producto = relationship('Producto')