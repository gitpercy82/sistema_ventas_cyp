from flask_appbuilder import ModelView
from flask_appbuilder.security.decorators import has_access 
from flask_appbuilder.models.sqla.interface import SQLAInterface
from app import appbuilder, db
from app.models.clientes import Cliente


class ClienteModelView(ModelView):
    route_base = '/clientes'
    datamodel = SQLAInterface(Cliente)
    
    label_columns = {
        'tipo_cliente': 'Tipo',
        'nombres_razon_social': 'Nombre / Razón Social',
        'documento': 'Documento',
        'correo': 'Email',
        'telefono_principal': 'Teléfono',
        'direccion': 'Dirección',
        'ciudad': 'Ciudad',
        'limite_credito': 'Límite Crédito',
        'estado': 'Estado',
        'fecha_registro': 'Fecha Registro'
    }
    
    list_columns = [
        'tipo_cliente', 'nombres_razon_social', 'documento',
        'telefono_principal', 'correo', 'ciudad',
        'limite_credito', 'estado'
    ]
    
    edit_columns = [
        'tipo_cliente', 'nombres_razon_social', 'documento',
        'correo', 'telefono_principal', 'telefono_secundario',
        'direccion', 'ciudad', 'departamento', 'pais',
        'limite_credito', 'estado'
    ]
    
    add_columns = edit_columns
    
    show_columns = [
        'id', 'tipo_cliente', 'nombres_razon_social', 'documento',
        'correo', 'telefono_principal', 'telefono_secundario',
        'direccion', 'ciudad', 'departamento', 'pais',
        'limite_credito', 'estado', 'fecha_registro'
    ]
    
    search_columns = [
        'tipo_cliente', 'nombres_razon_social', 'documento',
        'correo', 'telefono_principal', 'ciudad', 'estado'
    ]
    
    base_order = ('nombres_razon_social', 'asc')
    page_size = 20
    title = 'Gestión de Clientes'


appbuilder.add_view(ClienteModelView, "Clientes", icon="fa-users", category="Maestros")