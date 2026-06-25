from flask_appbuilder import ModelView
from flask_appbuilder.models.sqla.interface import SQLAInterface
from flask_appbuilder.security.decorators import has_access
from app import appbuilder, db
from app.models.maestros import Cliente


class ClienteModelView(ModelView):
    datamodel = SQLAInterface(Cliente)
    
    # Admin, Supervisor y Vendedor pueden gestionar clientes
    base_permissions = ['can_list', 'can_show', 'can_add', 'can_edit', 'can_delete']
    
    list_columns = ['nombres_razon_social', 'documento', 'tipo_cliente',
                    'telefono_principal', 'ciudad', 'estado']
    show_columns = ['tipo_cliente', 'nombres_razon_social', 'documento', 'correo',
                    'telefono_principal', 'telefono_secundario', 'direccion',
                    'ciudad', 'departamento', 'pais', 'limite_credito',
                    'estado', 'fecha_registro']
    add_columns = ['tipo_cliente', 'nombres_razon_social', 'documento', 'correo',
                   'telefono_principal', 'telefono_secundario', 'direccion',
                   'ciudad', 'departamento', 'pais', 'limite_credito', 'estado']
    edit_columns = add_columns
    
    search_columns = ['nombres_razon_social', 'documento', 'tipo_cliente',
                      'ciudad', 'estado', 'telefono_principal']
    
    label_columns = {
        'tipo_cliente': 'Tipo',
        'nombres_razon_social': 'Nombre / Razón Social',
        'documento': 'CI / NIT',
        'correo': 'Correo',
        'telefono_principal': 'Teléfono Principal',
        'telefono_secundario': 'Teléfono Secundario',
        'direccion': 'Dirección',
        'ciudad': 'Ciudad',
        'departamento': 'Departamento',
        'pais': 'País',
        'limite_credito': 'Límite de Crédito',
        'estado': 'Estado',
        'fecha_registro': 'Fecha Registro'
    }