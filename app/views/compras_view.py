from flask_appbuilder import ModelView
from flask_appbuilder.security.decorators import has_access 
from flask_appbuilder.models.sqla.interface import SQLAInterface
from app import appbuilder, db
from app.models.compras import Pedido, DetallePedido


class PedidoModelView(ModelView):
    route_base = '/pedidos'
    datamodel = SQLAInterface(Pedido)
    
    label_columns = {
        'codigo_pedido': 'Código',
        'id_usuario': 'Usuario',
        'id_proveedor': 'Proveedor',
        'fecha_pedido': 'Fecha Pedido',
        'fecha_entrega_estimada': 'Entrega Estimada',
        'condiciones_pago': 'Cond. Pago',
        'subtotal': 'Subtotal',
        'impuesto': 'IVA',
        'total_pedido': 'Total',
        'estado': 'Estado',
        'observaciones': 'Observaciones'
    }
    
    list_columns = [
        'codigo_pedido', 'fecha_pedido', 'id_proveedor',
        'total_pedido', 'fecha_entrega_estimada', 'estado'
    ]
    
    add_columns = [
        'codigo_pedido', 'id_proveedor', 'fecha_entrega_estimada',
        'condiciones_pago', 'subtotal', 'impuesto', 'total_pedido',
        'estado', 'observaciones'
    ]
    
    edit_columns = [
        'fecha_entrega_estimada', 'condiciones_pago', 'subtotal',
        'impuesto', 'total_pedido', 'estado', 'observaciones'
    ]
    
    show_columns = ['id'] + list_columns + ['observaciones']
    
    search_columns = ['codigo_pedido', 'id_proveedor', 'estado', 'fecha_pedido']
    base_order = ('fecha_pedido', 'desc')
    page_size = 20
    title = 'Pedidos a Proveedores'


class DetallePedidoModelView(ModelView):
    route_base = '/detalles-pedidos'
    datamodel = SQLAInterface(DetallePedido)
    
    label_columns = {
        'id_pedido': 'Pedido',
        'id_producto': 'Producto',
        'cantidad': 'Cantidad',
        'precio_compra_unitario': 'Precio Compra',
        'subtotal_item': 'Subtotal',
        'cantidad_recibida': 'Cant. Recibida'
    }
    
    list_columns = [
        'id_pedido', 'id_producto', 'cantidad',
        'precio_compra_unitario', 'subtotal_item', 'cantidad_recibida'
    ]
    
    add_columns = list_columns
    edit_columns = list_columns
    show_columns = ['id'] + list_columns
    
    search_columns = ['id_pedido', 'id_producto']
    base_order = ('id_pedido', 'desc')
    page_size = 20
    title = 'Detalles de Pedidos'


appbuilder.add_view(PedidoModelView, "Pedidos", icon="fa-truck", category="Compras")