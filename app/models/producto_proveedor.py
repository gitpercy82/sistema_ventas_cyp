from flask_appbuilder import Model
from sqlalchemy import Column, Integer, String, DateTime, Numeric, ForeignKey, Boolean, Enum, UniqueConstraint
from sqlalchemy.orm import relationship  # ← VERIFICAR QUE ESTÉ
from datetime import datetime
import enum


class EstadoProductoProveedor(enum.Enum):
    activo = "Activo"
    inactivo = "Inactivo"


class ProductoProveedor(Model):
    __tablename__ = 'producto_proveedor'
    __table_args__ = (
        UniqueConstraint('id_producto', 'id_proveedor', name='uq_producto_proveedor'),
    )
    
    id = Column(Integer, primary_key=True)
    id_producto = Column(Integer, ForeignKey('productos.id'), nullable=False)
    id_proveedor = Column(Integer, ForeignKey('proveedores.id'), nullable=False)
    precio_compra = Column(Numeric(12, 2), nullable=False)
    plazo_entrega = Column(Integer)
    preferido = Column(Boolean, default=False)
    estado = Column(Enum(EstadoProductoProveedor, native_enum=False), 
                   default=EstadoProductoProveedor.activo)
    fecha_registro = Column(DateTime, default=datetime.utcnow)
    
    # Relaciones
    producto = relationship('Producto', back_populates='proveedores_rel')
    proveedor = relationship('Proveedor', back_populates='productos_rel')
    
    def __repr__(self):
        return f"{self.producto} - {self.proveedor}"