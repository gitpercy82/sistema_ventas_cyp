from flask_appbuilder import ModelView
from flask_appbuilder.models.sqla.interface import SQLAInterface
from flask_appbuilder.security.decorators import has_access
from app import appbuilder, db
from app.models.transacciones import Pedido
from app.models.detalles import DetallePedido


class PedidoModelView(ModelView):
    datamodel = SQLAInterface(Pedido)
    
    # Admin y Almacén pueden gestionar pedidos
    base_permissions = ['can_list', 'can_show', 'can_add', 'can_edit', 'can_delete']
    
    list_columns = ['codigo_pedido', 'proveedor', 'usuario', 'fecha_pedido',
                    'fecha_entrega_estimada', 'total_pedido', 'estado']
    show_columns = ['codigo_pedido', 'usuario', 'proveedor', 'fecha_pedido',
                    'fecha_entrega_estimada', 'condiciones_pago',
                    'subtotal', 'impuesto', 'total_pedido',
                    'estado', 'observaciones']
    add_columns = ['codigo_pedido', 'proveedor', 'fecha_entrega_estimada',
                   'condiciones_pago', 'subtotal', 'impuesto', 'total_pedido',
                   'estado', 'observaciones']
    edit_columns = ['fecha_entrega_estimada', 'condiciones_pago',
                    'subtotal', 'impuesto', 'total_pedido',
                    'estado', 'observaciones']
    
    search_columns = ['codigo_pedido', 'proveedor', 'estado', 'fecha_pedido']
    
    label_columns = {
        'codigo_pedido': 'Código',
        'usuario': 'Usuario',
        'proveedor': 'Proveedor',
        'fecha_pedido': 'Fecha Pedido',
        'fecha_entrega_estimada': 'Entrega Estimada',
        'condiciones_pago': 'Condiciones Pago',
        'subtotal': 'Subtotal',
        'impuesto': 'Impuesto',
        'total_pedido': 'Total',
        'estado': 'Estado',
        'observaciones': 'Observaciones'
    }


class DetallePedidoModelView(ModelView):
    datamodel = SQLAInterface(DetallePedido)
    
    base_permissions = ['can_list', 'can_show', 'can_add', 'can_edit', 'can_delete']
    
    list_columns = ['pedido', 'producto', 'cantidad', 'precio_compra_unitario',
                    'subtotal_item', 'cantidad_recibida', 'estado']
    add_columns = ['pedido', 'producto', 'cantidad', 'precio_compra_unitario',
                   'subtotal_item', 'estado']
    edit_columns = ['cantidad', 'precio_compra_unitario', 'subtotal_item',
                    'cantidad_recibida', 'estado']
    
    label_columns = {
        'pedido': 'Pedido',
        'producto': 'Producto',
        'cantidad': 'Cantidad',
        'precio_compra_unitario': 'Precio Unitario',
        'subtotal_item': 'Subtotal',
        'cantidad_recibida': 'Cantidad Recibida',
        'estado': 'Estado'
    }