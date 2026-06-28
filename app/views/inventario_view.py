from flask_appbuilder import ModelView
from flask_appbuilder.security.decorators import has_access 
from flask_appbuilder.models.sqla.interface import SQLAInterface
from app import appbuilder, db
from app.models.inventario import Inventario, Almacen


class AlmacenModelView(ModelView):
    route_base = '/almacenes'
    datamodel = SQLAInterface(Almacen)
    
    label_columns = {
        'nombre_almacen': 'Nombre Almacén',
        'ubicacion': 'Ubicación',
        'responsable': 'Responsable',
        'estado': 'Estado',
        'fecha_creacion': 'Fecha Creación'
    }
    
    list_columns = ['nombre_almacen', 'ubicacion', 'responsable', 'estado']
    edit_columns = ['nombre_almacen', 'ubicacion', 'responsable', 'estado']
    add_columns = edit_columns
    show_columns = ['id', 'nombre_almacen', 'ubicacion', 'responsable', 'estado', 'fecha_creacion']
    search_columns = ['nombre_almacen', 'ubicacion', 'responsable', 'estado']
    
    base_order = ('nombre_almacen', 'asc')
    page_size = 20
    title = 'Gestión de Almacenes'


class InventarioModelView(ModelView):
    route_base = '/inventario'
    datamodel = SQLAInterface(Inventario)
    
    label_columns = {
        'id_producto': 'Producto',
        'id_almacen': 'Almacén',
        'cantidad_actual': 'Stock Actual',
        'stock_minimo': 'Stock Mínimo',
        'stock_maximo': 'Stock Máximo',
        'punto_reorden': 'Punto Reorden',
        'costo_promedio': 'Costo Promedio',
        'ultima_entrada': 'Última Entrada',
        'ultima_salida': 'Última Salida',
        'ultima_actualizacion': 'Última Actualización'
    }
    
    list_columns = [
        'id_producto', 'id_almacen', 'cantidad_actual',
        'stock_minimo', 'stock_maximo', 'punto_reorden',
        'costo_promedio', 'ultima_actualizacion'
    ]
    
    edit_columns = [
        'id_producto', 'id_almacen', 'cantidad_actual',
        'stock_minimo', 'stock_maximo', 'punto_reorden', 'costo_promedio'
    ]
    
    add_columns = edit_columns
    
    show_columns = [
        'id', 'id_producto', 'id_almacen', 'cantidad_actual',
        'stock_minimo', 'stock_maximo', 'punto_reorden', 'costo_promedio',
        'ultima_entrada', 'ultima_salida', 'ultima_actualizacion'
    ]
    
    search_columns = ['id_producto', 'id_almacen', 'cantidad_actual']
    base_order = ('id_producto', 'asc')
    page_size = 25
    title = 'Control de Inventario'


appbuilder.add_view(AlmacenModelView, "Almacenes", icon="fa-warehouse", category="Inventario")
appbuilder.add_view(InventarioModelView, "Stock", icon="fa-boxes", category="Inventario")