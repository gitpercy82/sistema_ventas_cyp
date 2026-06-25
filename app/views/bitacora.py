from flask_appbuilder import ModelView
from flask_appbuilder.models.sqla.interface import SQLAInterface
from flask_appbuilder.security.decorators import has_access
from app import appbuilder, db
from app.models.transacciones import Bitacora


class BitacoraModelView(ModelView):
    datamodel = SQLAInterface(Bitacora)
    
    # Solo lectura - la bitácora no se edita manualmente
    base_permissions = ['can_list', 'can_show']
    
    list_columns = ['fecha_hora', 'usuario', 'accion', 'tabla_afectada',
                    'registro_id', 'ip_address']
    show_columns = ['usuario', 'accion', 'tabla_afectada', 'registro_id',
                    'detalles', 'ip_address', 'user_agent', 'fecha_hora']
    
    # No se puede agregar ni editar
    add_columns = []
    edit_columns = []
    
    search_columns = ['usuario', 'accion', 'tabla_afectada', 'fecha_hora', 'ip_address']
    
    # Ordenar por fecha más reciente primero
    base_order = ('fecha_hora', 'desc')
    
    label_columns = {
        'usuario': 'Usuario',
        'accion': 'Acción',
        'tabla_afectada': 'Tabla Afectada',
        'registro_id': 'ID Registro',
        'detalles': 'Detalles',
        'ip_address': 'Dirección IP',
        'user_agent': 'Navegador',
        'fecha_hora': 'Fecha y Hora'
    }