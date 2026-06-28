from flask_appbuilder import ModelView
from flask_appbuilder.security.decorators import has_access 
from flask_appbuilder.models.sqla.interface import SQLAInterface
from app import appbuilder, db
from app.models.ventas import Venta, DetalleVenta, Factura
from app.models.cotizaciones import Cotizacion, DetalleCotizacion


class VentaModelView(ModelView):
    route_base = '/ventas'
    datamodel = SQLAInterface(Venta)
    
    label_columns = {
        'codigo_venta': 'Código',
        'id_cliente': 'Cliente',
        'id_usuario': 'Vendedor',
        'id_cotizacion': 'Cotización',
        'id_almacen': 'Almacén',
        'fecha_venta': 'Fecha',
        'forma_pago': 'Forma Pago',
        'plazo_credito': 'Plazo (días)',
        'subtotal': 'Subtotal',
        'impuesto': 'IVA',
        'descuento': 'Descuento',
        'total_final': 'Total',
        'estado': 'Estado',
        'observaciones': 'Observaciones'
    }
    
    list_columns = [
        'codigo_venta', 'fecha_venta', 'id_cliente',
        'forma_pago', 'total_final', 'estado'
    ]
    
    show_columns = [
        'id', 'codigo_venta', 'id_cliente', 'id_usuario',
        'id_cotizacion', 'id_almacen', 'fecha_venta', 'forma_pago',
        'plazo_credito', 'subtotal', 'impuesto', 'descuento',
        'total_final', 'estado', 'observaciones'
    ]
    
    add_columns = [
        'codigo_venta', 'id_cliente', 'id_almacen', 'fecha_venta',
        'forma_pago', 'plazo_credito', 'subtotal', 'impuesto',
        'descuento', 'total_final', 'estado', 'observaciones'
    ]
    
    edit_columns = [
        'forma_pago', 'plazo_credito', 'subtotal', 'impuesto',
        'descuento', 'total_final', 'estado', 'observaciones'
    ]
    
    search_columns = [
        'codigo_venta', 'id_cliente', 'forma_pago',
        'estado', 'fecha_venta'
    ]
    
    base_order = ('fecha_venta', 'desc')
    page_size = 20
    title = 'Gestión de Ventas'


class DetalleVentaModelView(ModelView):
    route_base = '/detalles-ventas'
    datamodel = SQLAInterface(DetalleVenta)
    
    label_columns = {
        'id_venta': 'Venta',
        'id_producto': 'Producto',
        'cantidad': 'Cantidad',
        'precio_unitario': 'Precio Unit.',
        'descuento_item': 'Descuento',
        'subtotal_item': 'Subtotal',
        'lote': 'Lote',
        'fecha_vencimiento': 'Vencimiento'
    }
    
    list_columns = [
        'id_venta', 'id_producto', 'cantidad',
        'precio_unitario', 'subtotal_item'
    ]
    
    add_columns = list_columns
    edit_columns = list_columns
    show_columns = ['id'] + list_columns
    
    search_columns = ['id_venta', 'id_producto']
    base_order = ('id_venta', 'desc')
    page_size = 20
    title = 'Detalles de Ventas'


class FacturaModelView(ModelView):
    route_base = '/facturas'
    datamodel = SQLAInterface(Factura)
    
    label_columns = {
        'numero_factura': 'Nro. Factura',
        'id_venta': 'Venta',
        'fecha_emision': 'Fecha Emisión',
        'fecha_vencimiento': 'Vencimiento',
        'nit_cliente': 'NIT Cliente',
        'razon_social_cliente': 'Razón Social',
        'codigo_control': 'Código Control',
        'subtotal': 'Subtotal',
        'iva': 'IVA',
        'total_factura': 'Total',
        'estado': 'Estado'
    }
    
    list_columns = [
        'numero_factura', 'fecha_emision', 'nit_cliente',
        'razon_social_cliente', 'total_factura', 'estado'
    ]
    
    add_columns = [
        'numero_factura', 'id_venta', 'fecha_emision',
        'fecha_vencimiento', 'nit_cliente', 'razon_social_cliente',
        'codigo_control', 'subtotal', 'iva', 'total_factura', 'estado'
    ]
    
    edit_columns = ['estado', 'observaciones']
    show_columns = ['id'] + list_columns + ['codigo_control', 'observaciones']
    
    search_columns = ['numero_factura', 'nit_cliente', 'estado', 'fecha_emision']
    base_order = ('fecha_emision', 'desc')
    page_size = 20
    title = 'Facturas'


class CotizacionModelView(ModelView):
    route_base = '/cotizaciones'
    datamodel = SQLAInterface(Cotizacion)
    
    label_columns = {
        'codigo_cotizacion': 'Código',
        'id_cliente': 'Cliente',
        'id_usuario': 'Vendedor',
        'fecha_emision': 'Fecha Emisión',
        'fecha_vencimiento': 'Vencimiento',
        'validez_dias': 'Validez (días)',
        'subtotal': 'Subtotal',
        'impuesto': 'IVA',
        'descuento': 'Descuento',
        'total_estimado': 'Total Estimado',
        'estado': 'Estado',
        'observaciones': 'Observaciones'
    }
    
    list_columns = [
        'codigo_cotizacion', 'fecha_emision', 'fecha_vencimiento',
        'id_cliente', 'total_estimado', 'estado'
    ]
    
    add_columns = [
        'codigo_cotizacion', 'id_cliente', 'fecha_vencimiento',
        'validez_dias', 'subtotal', 'impuesto', 'descuento',
        'total_estimado', 'estado', 'observaciones'
    ]
    
    edit_columns = [
        'fecha_vencimiento', 'subtotal', 'impuesto', 'descuento',
        'total_estimado', 'estado', 'observaciones'
    ]
    
    show_columns = ['id'] + list_columns + ['observaciones']
    
    search_columns = ['codigo_cotizacion', 'id_cliente', 'estado', 'fecha_emision']
    base_order = ('fecha_emision', 'desc')
    page_size = 20
    title = 'Cotizaciones'


class DetalleCotizacionModelView(ModelView):
    route_base = '/detalles-cotizaciones'
    datamodel = SQLAInterface(DetalleCotizacion)
    
    label_columns = {
        'id_cotizacion': 'Cotización',
        'id_producto': 'Producto',
        'cantidad': 'Cantidad',
        'precio_unitario': 'Precio Unit.',
        'descuento_item': 'Descuento',
        'subtotal_item': 'Subtotal'
    }
    
    list_columns = [
        'id_cotizacion', 'id_producto', 'cantidad',
        'precio_unitario', 'subtotal_item'
    ]
    
    add_columns = list_columns
    edit_columns = list_columns
    show_columns = ['id'] + list_columns
    
    search_columns = ['id_cotizacion', 'id_producto']
    base_order = ('id_cotizacion', 'desc')
    page_size = 20
    title = 'Detalles de Cotizaciones'


# Registrar vistas
appbuilder.add_view(VentaModelView, "Ventas", icon="fa-shopping-cart", category="Operaciones")
appbuilder.add_view(FacturaModelView, "Facturas", icon="fa-file-invoice", category="Operaciones")
appbuilder.add_view(CotizacionModelView, "Cotizaciones", icon="fa-file-text", category="Operaciones")