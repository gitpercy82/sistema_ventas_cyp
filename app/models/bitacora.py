from flask_appbuilder import Model
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from datetime import datetime


class Bitacora(Model):
    __tablename__ = 'bitacora'
    
    id = Column(Integer, primary_key=True)
    id_usuario = Column(Integer, ForeignKey('ab_user.id'), nullable=False)
    accion = Column(String(100), nullable=False)
    tabla_afectada = Column(String(100))
    registro_id = Column(Integer)
    detalles = Column(Text)
    ip_address = Column(String(45))
    user_agent = Column(String(255))
    fecha_hora = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"{self.accion} - {self.tabla_afectada}"