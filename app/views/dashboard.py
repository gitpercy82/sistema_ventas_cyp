from flask_appbuilder import BaseView, expose
from flask_appbuilder.security.decorators import has_access
from flask_login import current_user
from app import db
from app.models.transacciones import Venta, Cotizacion, Pedido
from app.models.productos import Producto, Inventario
from app.models.detalles import DetalleVenta  # ✅ IMPORTANTE: Importar DetalleVenta
from sqlalchemy import func
from datetime import datetime, timedelta

class DashboardView(BaseView):
    default_view = 'dashboard'
    
    @expose('/')
    @has_access
    def dashboard(self):
        # Obtener ventas del mes actual
        hoy = datetime.now()
        inicio_mes = hoy.replace(day=1, hour=0, minute=0, second=0)
        
        # Total ventas del mes
        total_ventas_mes = db.session.query(func.sum(Venta.total_final))\
            .filter(Venta.fecha_venta >= inicio_mes, Venta.estado == 'pagada')\
            .scalar() or 0
        
        # Ventas por día (últimos 7 días)
        ventas_dias = []
        labels_dias = []
        for i in range(6, -1, -1):
            dia = hoy - timedelta(days=i)
            dia_inicio = dia.replace(hour=0, minute=0, second=0)
            dia_fin = dia.replace(hour=23, minute=59, second=59)
            total = db.session.query(func.sum(Venta.total_final))\
                .filter(Venta.fecha_venta.between(dia_inicio, dia_fin))\
                .scalar() or 0
            ventas_dias.append(float(total))
            labels_dias.append(dia.strftime('%d/%m'))
        
        # Productos con stock bajo
        stock_bajo = db.session.query(Inventario, Producto)\
            .join(Producto, Inventario.id_producto == Producto.id_producto)\
            .filter(Inventario.cantidad_actual <= Inventario.punto_reorden)\
            .limit(5).all()
        
        # Top 5 productos más vendidos
        top_productos = db.session.query(
            Producto.nombre_producto,
            func.sum(DetalleVenta.cantidad).label('total_vendido')
        ).join(DetalleVenta, DetalleVenta.id_producto == Producto.id_producto)\
         .group_by(Producto.id_producto, Producto.nombre_producto)\
         .order_by(func.sum(DetalleVenta.cantidad).desc())\
         .limit(5).all()
        
        # Cotizaciones pendientes
        cotizaciones_pendientes = db.session.query(func.count(Cotizacion.id_cotizacion))\
            .filter(Cotizacion.estado == 'vigente').scalar() or 0
        
        # Pedidos pendientes
        pedidos_pendientes = db.session.query(func.count(Pedido.id_pedido))\
            .filter(Pedido.estado.in_(['pendiente', 'aprobado'])).scalar() or 0
        
        return self.render_template(
            'dashboard.html',
            total_ventas_mes=float(total_ventas_mes),
            labels_dias=labels_dias,
            ventas_dias=ventas_dias,
            stock_bajo=stock_bajo,
            top_productos=top_productos,
            cotizaciones_pendientes=cotizaciones_pendientes,
            pedidos_pendientes=pedidos_pendientes,
            usuario=current_user
        )