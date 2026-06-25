from app import db
from sqlalchemy import Column, Integer, String, DateTime, Enum, Numeric, ForeignKey, Date, Text
from sqlalchemy.orm import relationship
from flask_appbuilder import Model
from datetime import datetime

class Pedido(Model):
    __tablename__ = 'pedidos'
    id_pedido = Column(Integer, primary_key=True, autoincrement=True)
    codigo_pedido = Column(String(30), unique=True, nullable=False)
    id_usuario = Column(Integer, ForeignKey('usuario.id_usuario'))
    id_proveedor = Column(Integer, ForeignKey('proveedores.id_proveedor'))
    fecha_pedido = Column(DateTime, default=datetime.utcnow)
    fecha_entrega_estimada = Column(Date)
    condiciones_pago = Column(String(100))
    subtotal = Column(Numeric(12,2), default=0.00)
    impuesto = Column(Numeric(12,2), default=0.00)
    total_pedido = Column(Numeric(12,2), default=0.00)
    estado = Column(Enum('pendiente', 'aprobado', 'recibido', 'parcial', 'anulado'), default='pendiente')
    observaciones = Column(Text)
    
    usuario = relationship('Usuario', back_populates='pedidos')
    proveedor = relationship('Proveedor', back_populates='pedidos')
    detalles = relationship('DetallePedido', back_populates='pedido')

class Cotizacion(Model):
    __tablename__ = 'cotizacion'
    id_cotizacion = Column(Integer, primary_key=True, autoincrement=True)
    codigo_cotizacion = Column(String(30), unique=True, nullable=False)
    id_cliente = Column(Integer, ForeignKey('clientes.id_cliente'))
    id_usuario = Column(Integer, ForeignKey('usuario.id_usuario'))
    fecha_emision = Column(DateTime, default=datetime.utcnow)
    fecha_vencimiento = Column(Date, nullable=False)
    validez_dias = Column(Integer, nullable=False)
    subtotal = Column(Numeric(12,2), default=0.00)
    impuesto = Column(Numeric(12,2), default=0.00)
    descuento = Column(Numeric(12,2), default=0.00)
    total_estimado = Column(Numeric(12,2), default=0.00)
    estado = Column(Enum('vigente', 'aprobada', 'vencida', 'rechazada', 'convertida'), default='vigente')
    observaciones = Column(Text)
    
    cliente = relationship('Cliente', back_populates='cotizaciones')
    usuario = relationship('Usuario', back_populates='cotizaciones')
    detalles = relationship('DetalleCotizacion', back_populates='cotizacion')

class Venta(Model):
    __tablename__ = 'ventas'
    id_venta = Column(Integer, primary_key=True, autoincrement=True)
    codigo_venta = Column(String(30), unique=True, nullable=False)
    id_cliente = Column(Integer, ForeignKey('clientes.id_cliente'))
    id_usuario = Column(Integer, ForeignKey('usuario.id_usuario'))
    id_cotizacion = Column(Integer, ForeignKey('cotizacion.id_cotizacion'), nullable=True)
    id_almacen = Column(Integer, ForeignKey('almacenes.id_almacen'))
    fecha_venta = Column(DateTime, default=datetime.utcnow)
    forma_pago = Column(Enum('contado', 'credito', 'tarjeta', 'transferencia', 'mixto'), nullable=False)
    plazo_credito = Column(Integer)
    subtotal = Column(Numeric(12,2), nullable=False)
    impuesto = Column(Numeric(12,2), nullable=False)
    descuento = Column(Numeric(12,2), default=0.00)
    total_final = Column(Numeric(12,2), nullable=False)
    estado = Column(Enum('pendiente', 'pagada', 'parcial', 'anulada', 'devuelta'), default='pendiente')
    observaciones = Column(Text)
    
    cliente = relationship('Cliente', back_populates='ventas')
    usuario = relationship('Usuario', back_populates='ventas')
    almacen = relationship('Almacen', back_populates='ventas')
    detalles = relationship('DetalleVenta', back_populates='venta')
    factura = relationship('Factura', back_populates='venta', uselist=False)

class Factura(Model):
    __tablename__ = 'facturas'
    id_factura = Column(Integer, primary_key=True, autoincrement=True)
    numero_factura = Column(String(30), unique=True, nullable=False)
    id_venta = Column(Integer, ForeignKey('ventas.id_venta'), unique=True)
    fecha_emision = Column(DateTime, default=datetime.utcnow)
    fecha_vencimiento = Column(Date)
    nit_cliente = Column(String(20), nullable=False)
    razon_social_cliente = Column(String(200), nullable=False)
    codigo_control = Column(String(50))
    subtotal = Column(Numeric(12,2), nullable=False)
    iva = Column(Numeric(12,2), nullable=False)
    total_factura = Column(Numeric(12,2), nullable=False)
    estado = Column(Enum('emitida', 'anulada', 'vencida', 'pagada'), default='emitida')
    observaciones = Column(Text)
    
    venta = relationship('Venta', back_populates='factura')

class Pago(Model):
    __tablename__ = 'pagos'
    id_pago = Column(Integer, primary_key=True, autoincrement=True)
    id_venta = Column(Integer, ForeignKey('ventas.id_venta'), nullable=True)
    id_pedido = Column(Integer, ForeignKey('pedidos.id_pedido'), nullable=True)
    id_cliente = Column(Integer, ForeignKey('clientes.id_cliente'), nullable=True)
    id_proveedor = Column(Integer, ForeignKey('proveedores.id_proveedor'), nullable=True)
    tipo_pago = Column(Enum('cobro', 'pago'), nullable=False)
    monto = Column(Numeric(12,2), nullable=False)
    metodo_pago = Column(Enum('efectivo', 'tarjeta', 'transferencia', 'cheque'), nullable=False)
    fecha_pago = Column(DateTime, default=datetime.utcnow)
    estado = Column(Enum('registrado', 'anulado'), default='registrado')
    observaciones = Column(Text)

class Bitacora(Model):
    __tablename__ = 'bitacora'
    id_bitacora = Column(Integer, primary_key=True, autoincrement=True)
    id_usuario = Column(Integer, ForeignKey('usuario.id_usuario'))
    accion = Column(String(100), nullable=False)
    tabla_afectada = Column(String(100))
    registro_id = Column(Integer)
    detalles = Column(Text)
    ip_address = Column(String(45))
    user_agent = Column(String(255))
    fecha_hora = Column(DateTime, default=datetime.utcnow)
    usuario = relationship('Usuario', back_populates='bitacoras')