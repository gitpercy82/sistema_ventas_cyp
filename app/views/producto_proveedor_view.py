from flask_appbuilder import ModelView
from flask_appbuilder.models.sqla.interface import SQLAInterface
from app import appbuilder
from app.models.producto_proveedor import ProductoProveedor


class ProductoProveedorModelView(ModelView):
    route_base = '/producto-proveedor'
    datamodel = SQLAInterface(ProductoProveedor)
    
    label_columns = {
        'id_producto': 'Producto',
        'id_proveedor': 'Proveedor',
        'precio_compra': 'Precio Compra',
        'plazo_entrega': 'Plazo Entrega (días)',
        'preferido': 'Preferido',
        'estado': 'Estado',
        'fecha_registro': 'Fecha Registro'
    }
    
    list_columns = [
        'id_producto', 'id_proveedor', 'precio_compra',
        'plazo_entrega', 'preferido', 'estado'
    ]
    
    add_columns = [
        'id_producto', 'id_proveedor', 'precio_compra',
        'plazo_entrega', 'preferido', 'estado'
    ]
    
    edit_columns = add_columns
    show_columns = ['id'] + list_columns + ['fecha_registro']
    search_columns = ['id_producto', 'id_proveedor', 'preferido', 'estado']
    
    base_order = ('id_producto', 'asc')
    page_size = 20
    title = 'Producto - Proveedor'


appbuilder.add_view(
    ProductoProveedorModelView,
    "Producto-Proveedor",
    icon="fa-link",
    category="Maestros"
)