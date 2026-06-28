from flask_appbuilder import ModelView
from flask_appbuilder.security.decorators import has_access 
from flask_appbuilder.models.sqla.interface import SQLAInterface
from app import appbuilder, db
from app.models.proveedores import Proveedor


class ProveedorModelView(ModelView):
    route_base = '/proveedores'
    datamodel = SQLAInterface(Proveedor)
    
    label_columns = {
        'razon_social': 'Razón Social',
        'nit': 'NIT',
        'nombre_contacto': 'Persona Contacto',
        'cargo_contacto': 'Cargo',
        'correo': 'Email',
        'telefono': 'Teléfono Fijo',
        'celular': 'Celular',
        'direccion': 'Dirección',
        'ciudad': 'Ciudad',
        'condiciones_pago': 'Cond. Pago',
        'plazo_entrega': 'Plazo Entrega (días)',
        'estado': 'Estado',
        'fecha_registro': 'Fecha Registro'
    }
    
    list_columns = [
        'razon_social', 'nit', 'nombre_contacto', 'telefono',
        'celular', 'correo', 'ciudad', 'condiciones_pago', 'estado'
    ]
    
    edit_columns = [
        'razon_social', 'nit', 'nombre_contacto', 'cargo_contacto',
        'correo', 'telefono', 'celular', 'direccion', 'ciudad',
        'departamento', 'pais', 'condiciones_pago', 'plazo_entrega', 'estado'
    ]
    
    add_columns = edit_columns
    
    show_columns = [
        'id', 'razon_social', 'nit', 'nombre_contacto', 'cargo_contacto',
        'correo', 'telefono', 'celular', 'direccion', 'ciudad',
        'departamento', 'pais', 'condiciones_pago', 'plazo_entrega',
        'estado', 'fecha_registro'
    ]
    
    search_columns = [
        'razon_social', 'nit', 'nombre_contacto', 'correo',
        'telefono', 'ciudad', 'condiciones_pago', 'estado'
    ]
    
    base_order = ('razon_social', 'asc')
    page_size = 20
    title = 'Gestión de Proveedores'


appbuilder.add_view(ProveedorModelView, "Proveedores", icon="fa-truck-loading", category="Maestros")