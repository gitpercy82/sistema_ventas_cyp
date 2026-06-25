from flask_appbuilder import ModelView
from flask_appbuilder.models.sqla.interface import SQLAInterface
from flask_appbuilder.security.decorators import has_access
from app import appbuilder, db
from app.models.transacciones import Cotizacion
from app.models.detalles import DetalleCotizacion


class CotizacionModelView(ModelView):
    datamodel = SQLAInterface(Cotizacion)
    
    # Admin y Vendedor pueden gestionar cotizaciones
    base_permissions = ['can_list', 'can_show', 'can_add', 'can_edit', 'can_delete']
    
    list_columns = ['codigo_cotizacion', 'cliente', 'fecha_emision',
                    'fecha_vencimiento', 'total_estimado', 'estado']
    show_columns = ['codigo_cotizacion', 'cliente', 'usuario',
                    'fecha_emision', 'fecha_vencimiento', 'validez_dias',
                    'subtotal', 'impuesto', 'descuento', 'total_estimado',
                    'estado', 'observaciones']
    add_columns = ['codigo_cotizacion', 'cliente', 'fecha_vencimiento',
                   'validez_dias', 'subtotal', 'impuesto', 'descuento',
                   'total_estimado', 'estado', 'observaciones']
    edit_columns = ['fecha_vencimiento', 'validez_dias',
                    'subtotal', 'impuesto', 'descuento', 'total_estimado',
                    'estado', 'observaciones']
    
    search_columns = ['codigo_cotizacion', 'cliente', 'estado', 'fecha_emision']
    
    label_columns = {
        'codigo_cotizacion': 'Código',
        'cliente': 'Cliente',
        'usuario': 'Usuario',
        'fecha_emision': 'Fecha Emisión',
        'fecha_vencimiento': 'Fecha Vencimiento',
        'validez_dias': 'Validez (días)',
        'subtotal': 'Subtotal',
        'impuesto': 'Impuesto',
        'descuento': 'Descuento',
        'total_estimado': 'Total Estimado',
        'estado': 'Estado',
        'observaciones': 'Observaciones'
    }


class DetalleCotizacionModelView(ModelView):
    datamodel = SQLAInterface(DetalleCotizacion)
    
    base_permissions = ['can_list', 'can_show', 'can_add', 'can_edit', 'can_delete']
    
    list_columns = ['cotizacion', 'producto', 'cantidad', 'precio_unitario',
                    'descuento_item', 'subtotal_item']
    add_columns = ['cotizacion', 'producto', 'cantidad', 'precio_unitario',
                   'descuento_item', 'subtotal_item']
    edit_columns = add_columns
    
    label_columns = {
        'cotizacion': 'Cotización',
        'producto': 'Producto',
        'cantidad': 'Cantidad',
        'precio_unitario': 'Precio Unitario',
        'descuento_item': 'Descuento',
        'subtotal_item': 'Subtotal'
    }