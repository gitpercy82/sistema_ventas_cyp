from flask_appbuilder import ModelView
from flask_appbuilder.security.decorators import has_access 
from flask_appbuilder.models.sqla.interface import SQLAInterface
from app import appbuilder, db
from app.models.productos import Producto, CategoriaProducto


class CategoriaProductoModelView(ModelView):
    route_base = '/categorias'
    datamodel = SQLAInterface(CategoriaProducto)
    
    label_columns = {
        'nombre_categoria': 'Nombre Categoría',
        'descripcion': 'Descripción',
        'categoria_padre': 'Categoría Padre',
        'estado': 'Estado'
    }
    
    list_columns = ['nombre_categoria', 'descripcion', 'categoria_padre', 'estado']
    edit_columns = ['nombre_categoria', 'descripcion', 'categoria_padre', 'estado']
    add_columns = edit_columns
    show_columns = ['id', 'nombre_categoria', 'descripcion', 'categoria_padre', 'estado']
    search_columns = ['nombre_categoria', 'estado']
    
    base_order = ('nombre_categoria', 'asc')
    page_size = 20
    title = 'Categorías de Productos'


class ProductoModelView(ModelView):
    route_base = '/productos'
    datamodel = SQLAInterface(Producto)
    
    label_columns = {
        'codigo_producto': 'Código',
        'nombre_producto': 'Nombre Producto',
        'descripcion': 'Descripción',
        'id_categoria': 'Categoría',
        'unidad_medida': 'Unidad',
        'precio_venta': 'Precio Venta',
        'precio_mayorista': 'Precio Mayorista',
        'impuesto_aplicable': 'IVA %',
        'estado': 'Estado',
        'fecha_creacion': 'Fecha Creación'
    }
    
    list_columns = [
        'codigo_producto', 'nombre_producto', 'id_categoria',
        'unidad_medida', 'precio_venta', 'precio_mayorista', 'estado'
    ]
    
    edit_columns = [
        'codigo_producto', 'nombre_producto', 'descripcion',
        'id_categoria', 'unidad_medida', 'precio_venta',
        'precio_mayorista', 'impuesto_aplicable', 'estado'
    ]
    
    add_columns = edit_columns
    
    show_columns = [
        'id', 'codigo_producto', 'nombre_producto', 'descripcion',
        'id_categoria', 'unidad_medida', 'precio_venta',
        'precio_mayorista', 'impuesto_aplicable', 'estado', 'fecha_creacion'
    ]
    
    search_columns = [
        'codigo_producto', 'nombre_producto', 'id_categoria',
        'unidad_medida', 'estado'
    ]
    
    base_order = ('nombre_producto', 'asc')
    page_size = 20
    title = 'Gestión de Productos'


appbuilder.add_view(CategoriaProductoModelView, "Categorías", icon="fa-tags", category="Maestros")
appbuilder.add_view(ProductoModelView, "Productos", icon="fa-box", category="Maestros")