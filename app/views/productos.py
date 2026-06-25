from flask_appbuilder import ModelView
from flask_appbuilder.models.sqla.interface import SQLAInterface
from flask_appbuilder.security.decorators import has_access
from app import appbuilder, db
from app.models.productos import Producto, ProductoProveedor, Inventario
from app.models.maestros import CategoriaProducto, Almacen, Proveedor


class ProductoModelView(ModelView):
    datamodel = SQLAInterface(Producto)
    
    # Admin y Almacén pueden gestionar productos
    base_permissions = ['can_list', 'can_show', 'can_add', 'can_edit', 'can_delete']
    
    list_columns = ['codigo_producto', 'nombre_producto', 'categoria',
                    'precio_venta', 'unidad_medida', 'estado']
    show_columns = ['codigo_producto', 'nombre_producto', 'descripcion',
                    'categoria', 'unidad_medida', 'precio_venta',
                    'precio_mayorista', 'impuesto_aplicable',
                    'estado', 'fecha_creacion']
    add_columns = ['codigo_producto', 'nombre_producto', 'descripcion',
                   'categoria', 'unidad_medida', 'precio_venta',
                   'precio_mayorista', 'impuesto_aplicable', 'estado']
    edit_columns = add_columns
    
    search_columns = ['codigo_producto', 'nombre_producto', 'categoria', 'estado']
    
    label_columns = {
        'codigo_producto': 'Código',
        'nombre_producto': 'Nombre',
        'descripcion': 'Descripción',
        'categoria': 'Categoría',
        'unidad_medida': 'Unidad',
        'precio_venta': 'Precio Venta',
        'precio_mayorista': 'Precio Mayorista',
        'impuesto_aplicable': 'IVA (%)',
        'estado': 'Estado',
        'fecha_creacion': 'Fecha Creación'
    }


class CategoriaProductoModelView(ModelView):
    datamodel = SQLAInterface(CategoriaProducto)
    
    base_permissions = ['can_list', 'can_show', 'can_add', 'can_edit', 'can_delete']
    
    list_columns = ['nombre_categoria', 'descripcion', 'estado']
    show_columns = ['nombre_categoria', 'descripcion', 'estado']
    add_columns = ['nombre_categoria', 'descripcion', 'estado']
    edit_columns = add_columns
    
    label_columns = {
        'nombre_categoria': 'Nombre',
        'descripcion': 'Descripción',
        'estado': 'Estado'
    }


class AlmacenModelView(ModelView):
    datamodel = SQLAInterface(Almacen)
    
    base_permissions = ['can_list', 'can_show', 'can_add', 'can_edit', 'can_delete']
    
    list_columns = ['nombre_almacen', 'ubicacion', 'responsable', 'estado']
    show_columns = ['nombre_almacen', 'ubicacion', 'responsable', 'estado', 'fecha_creacion']
    add_columns = ['nombre_almacen', 'ubicacion', 'responsable', 'estado']
    edit_columns = add_columns
    
    label_columns = {
        'nombre_almacen': 'Nombre',
        'ubicacion': 'Ubicación',
        'responsable': 'Responsable',
        'estado': 'Estado',
        'fecha_creacion': 'Fecha Creación'
    }


class ProductoProveedorModelView(ModelView):
    datamodel = SQLAInterface(ProductoProveedor)
    
    base_permissions = ['can_list', 'can_show', 'can_add', 'can_edit', 'can_delete']
    
    list_columns = ['producto', 'proveedor', 'precio_compra', 'plazo_entrega', 'preferido', 'estado']
    add_columns = ['producto', 'proveedor', 'precio_compra', 'plazo_entrega', 'preferido', 'estado']
    edit_columns = add_columns
    
    label_columns = {
        'producto': 'Producto',
        'proveedor': 'Proveedor',
        'precio_compra': 'Precio Compra',
        'plazo_entrega': 'Plazo Entrega (días)',
        'preferido': '¿Preferido?',
        'estado': 'Estado',
        'fecha_registro': 'Fecha Registro'
    }


class InventarioModelView(ModelView):
    datamodel = SQLAInterface(Inventario)
    
    base_permissions = ['can_list', 'can_show', 'can_add', 'can_edit', 'can_delete']
    
    list_columns = ['producto', 'almacen', 'cantidad_actual', 'stock_minimo',
                    'stock_maximo', 'punto_reorden', 'ultima_actualizacion']
    show_columns = ['producto', 'almacen', 'cantidad_actual', 'stock_minimo',
                    'stock_maximo', 'punto_reorden', 'costo_promedio',
                    'ultima_entrada', 'ultima_salida', 'ultima_actualizacion']
    add_columns = ['producto', 'almacen', 'cantidad_actual', 'stock_minimo',
                   'stock_maximo', 'punto_reorden', 'costo_promedio']
    edit_columns = ['cantidad_actual', 'stock_minimo', 'stock_maximo',
                    'punto_reorden', 'costo_promedio']
    
    search_columns = ['producto', 'almacen']
    
    label_columns = {
        'producto': 'Producto',
        'almacen': 'Almacén',
        'cantidad_actual': 'Cantidad Actual',
        'stock_minimo': 'Stock Mínimo',
        'stock_maximo': 'Stock Máximo',
        'punto_reorden': 'Punto de Reorden',
        'costo_promedio': 'Costo Promedio',
        'ultima_entrada': 'Última Entrada',
        'ultima_salida': 'Última Salida',
        'ultima_actualizacion': 'Última Actualización'
    }