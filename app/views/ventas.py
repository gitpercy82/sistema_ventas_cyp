from flask_appbuilder import ModelView
from flask_appbuilder.security.decorators import has_access
from app import appbuilder, db
from app.models.transacciones import Venta
from app.models.detalles import DetalleVenta
from flask import flash
from flask_appbuilder.models.sqla.interface import SQLAInterface

class VentaModelView(ModelView):
    datamodel = SQLAInterface(Venta)
    
    # Restricción: Solo Admin, Supervisor y Vendedor pueden ver ventas
    base_permissions = ['can_list', 'can_show', 'can_add', 'can_edit', 'can_delete']

    # Columnas que se muestran en la lista
    list_columns = ['codigo_venta', 'cliente', 'fecha_venta', 'total_final', 'forma_pago', 'estado']
    
    # Columnas que se muestran en el detalle
    show_columns = ['codigo_venta', 'cliente', 'usuario', 'fecha_venta', 
                    'forma_pago', 'subtotal', 'impuesto', 'descuento', 
                    'total_final', 'estado']
    
    # Columnas para agregar
    add_columns = ['codigo_venta', 'cliente', 'almacen', 'forma_pago', 
                   'subtotal', 'impuesto', 'total_final']
    
    # Columnas para editar
    edit_columns = add_columns
    
    # ✅ SOLUCIÓN: Definir columnas de búsqueda (SOLO columnas simples, NO relaciones)
    search_columns = ['codigo_venta', 'fecha_venta', 'forma_pago', 'estado']
    
    # Etiquetas personalizadas
    label_columns = {
        'codigo_venta': 'Código',
        'cliente': 'Cliente',
        'total_final': 'Total',
        'forma_pago': 'Forma de Pago',
        'fecha_venta': 'Fecha',
        'estado': 'Estado'
    }

    # Filtrar según rol del usuario
    def pre_get_list(self):
        from flask_login import current_user
        user = current_user
        if user and hasattr(user, 'roles'):
            role_names = [role.name for role in user.roles]
            if 'Vendedor' in role_names and 'Admin' not in role_names:
                self.base_filters = [
                    ('id_usuario', self._FilterEqual, user.id)
                ]