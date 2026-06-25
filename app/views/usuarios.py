from flask_appbuilder import ModelView
from flask_appbuilder.models.sqla.interface import SQLAInterface
from flask_appbuilder.security.decorators import has_access
from app import appbuilder, db
from app.models.usuarios import Usuario, Rol


class UsuarioModelView(ModelView):
    datamodel = SQLAInterface(Usuario)
    
    # Solo Admin puede gestionar usuarios
    base_permissions = ['can_list', 'can_show', 'can_add', 'can_edit', 'can_delete']
    
    list_columns = ['nombres', 'apellidos', 'correo_electronico', 'rol', 'estado', 'fecha_registro']
    show_columns = ['nombres', 'apellidos', 'documento_identidad', 'correo_electronico',
                    'telefono', 'direccion', 'rol', 'estado', 'ultimo_acceso', 'fecha_registro']
    add_columns = ['nombres', 'apellidos', 'documento_identidad', 'correo_electronico',
                   'contraseña', 'telefono', 'direccion', 'rol', 'estado']
    edit_columns = ['nombres', 'apellidos', 'documento_identidad', 'correo_electronico',
                    'telefono', 'direccion', 'rol', 'estado']
    
    search_columns = ['nombres', 'apellidos', 'correo_electronico', 'estado', 'rol']
    
    label_columns = {
        'nombres': 'Nombres',
        'apellidos': 'Apellidos',
        'correo_electronico': 'Correo',
        'documento_identidad': 'Documento',
        'contraseña': 'Contraseña',
        'telefono': 'Teléfono',
        'direccion': 'Dirección',
        'rol': 'Rol',
        'estado': 'Estado',
        'ultimo_acceso': 'Último Acceso',
        'fecha_registro': 'Fecha Registro'
    }
    
    # Ocultar la contraseña en la vista de detalle
    show_fieldsets = [
        ('Información Personal', {
            'fields': ['nombres', 'apellidos', 'documento_identidad', 'correo_electronico',
                      'telefono', 'direccion']
        }),
        ('Sistema', {
            'fields': ['rol', 'estado', 'ultimo_acceso', 'fecha_registro']
        })
    ]


class RolModelView(ModelView):
    datamodel = SQLAInterface(Rol)
    
    base_permissions = ['can_list', 'can_show', 'can_add', 'can_edit', 'can_delete']
    
    list_columns = ['nombre_rol', 'descripcion', 'nivel_acceso', 'estado']
    show_columns = ['nombre_rol', 'descripcion', 'nivel_acceso', 'estado', 'fecha_creacion']
    add_columns = ['nombre_rol', 'descripcion', 'nivel_acceso', 'estado']
    edit_columns = add_columns
    
    label_columns = {
        'nombre_rol': 'Nombre del Rol',
        'descripcion': 'Descripción',
        'nivel_acceso': 'Nivel de Acceso',
        'estado': 'Estado',
        'fecha_creacion': 'Fecha Creación'
    }