from flask_appbuilder import Model
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from flask_appbuilder.security.sqla.models import User
from datetime import datetime

class UsuarioExtendido(Model):
    """Extiende el usuario base de FAB con campos del negocio"""
    __tablename__ = 'usuario_extendido'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('ab_user.id'), unique=True)
    user = relationship("User", foreign_keys=[user_id])
    
    documento_identidad = Column(String(20), unique=True)
    telefono = Column(String(20))
    direccion = Column(String(255))
    ultimo_acceso = Column(DateTime)
    
    def __repr__(self):
        return f"{self.user.first_name} {self.user.last_name}"