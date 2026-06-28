from flask_appbuilder import Model
from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime

class Reporte(Model):
    __tablename__ = 'reportes'
    
    id = Column(Integer, primary_key=True)
    tipo_reporte = Column(String(100), nullable=False)
    nombre_reporte = Column(String(200), nullable=False)
    formato = Column(String(20), default='PDF')
    fecha_generacion = Column(DateTime)
    parametros_utilizados = Column(Text)
    ruta_archivo = Column(String(255))
    descripcion = Column(String(255))
    
    def __repr__(self):
        return self.nombre_reporte