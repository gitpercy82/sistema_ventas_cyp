from flask_appbuilder import expose, BaseView
from flask_appbuilder.security.decorators import has_access
from sqlalchemy import func, extract
from datetime import datetime, timedelta
from app import appbuilder, db
from app.models.ventas import Venta, DetalleVenta, EstadoVenta
from app.models.productos import Producto
from app.models.clientes import Cliente
from app.models.compras import Pedido, EstadoPedido
from app.models.inventario import Inventario


class DashboardView(BaseView):
    """Dashboard principal con KPIs y gráficas"""
    
    default_view = 'dashboard'
    route_base = '/dashboard'
    template = 'dashboard.html'
    
    @expose('/')
    @has_access
    def dashboard(self):
        try:
            hoy = datetime.utcnow()
            inicio_mes = hoy.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
            
            # ============================================
            # 1. KPIs PRINCIPALES
            # ============================================
            
            # Ventas del mes
            ventas_mes = db.session.query(func.sum(Venta.total_final))\
                .filter(
                    Venta.fecha_venta >= inicio_mes,
                    Venta.estado == EstadoVenta.pagada
                ).scalar() or 0.0
            
            # Ventas de hoy
            ventas_hoy = db.session.query(func.sum(Venta.total_final))\
                .filter(
                    func.date(Venta.fecha_venta) == hoy.date(),
                    Venta.estado == EstadoVenta.pagada
                ).scalar() or 0.0
            
            # Clientes activos
            clientes_activos = db.session.query(func.count(Cliente.id))\
                .filter(Cliente.estado == 'activo').scalar() or 0
            
            # Total productos
            total_productos = db.session.query(func.count(Producto.id)).scalar() or 0
            
            # Pedidos pendientes
            pedidos_pendientes = db.session.query(func.count(Pedido.id))\
                .filter(Pedido.estado == EstadoPedido.pendiente).scalar() or 0
            
            # Stock bajo (productos con cantidad < stock_minimo)
            stock_bajo = db.session.query(func.count(Inventario.id))\
                .filter(Inventario.cantidad_actual < Inventario.stock_minimo).scalar() or 0
            
            # Total ventas (cantidad)
            total_ventas = db.session.query(func.count(Venta.id))\
                .filter(Venta.estado == EstadoVenta.pagada).scalar() or 0
            
            # ============================================
            # 2. DATOS PARA GRÁFICA DE VENTAS (últimos 30 días)
            # ============================================
            labels_ventas = []
            datos_ventas = []
            
            for i in range(29, -1, -1):
                dia = hoy - timedelta(days=i)
                # Usar comparación de fechas compatible con MySQL
                total = db.session.query(func.sum(Venta.total_final))\
                    .filter(
                        func.date(Venta.fecha_venta) == dia.date(),
                        Venta.estado == EstadoVenta.pagada
                    ).scalar() or 0
                labels_ventas.append(dia.strftime('%d/%m'))
                datos_ventas.append(float(total))
            
            # ============================================
            # 3. VENTAS POR FORMA DE PAGO
            # ============================================
            formas_pago_data = db.session.query(
                Venta.forma_pago,
                func.sum(Venta.total_final)
            ).filter(
                Venta.estado == EstadoVenta.pagada
            ).group_by(Venta.forma_pago).all()
            
            formas_pago_labels = [str(fp[0].value) for fp in formas_pago_data]
            formas_pago_datos = [float(fp[1]) for fp in formas_pago_data]
            
            # ============================================
            # 4. TOP 5 PRODUCTOS MÁS VENDIDOS
            # ============================================
            top_productos = db.session.query(
                Producto.nombre_producto,
                func.sum(DetalleVenta.cantidad)
            ).join(
                DetalleVenta, DetalleVenta.id_producto == Producto.id
            ).join(
                Venta, DetalleVenta.id_venta == Venta.id
            ).filter(
                Venta.estado == EstadoVenta.pagada
            ).group_by(
                Producto.id, Producto.nombre_producto
            ).order_by(
                func.sum(DetalleVenta.cantidad).desc()
            ).limit(5).all()
            
            top_productos_labels = [p[0] for p in top_productos]
            top_productos_data = [float(p[1]) for p in top_productos]
            
            # ============================================
            # 5. VENTAS POR MES (últimos 6 meses)
            # ============================================
            ventas_mensuales_labels = []
            ventas_mensuales_datos = []
            
            for i in range(5, -1, -1):
                # Calcular mes y año
                mes_fecha = hoy - timedelta(days=i*30)
                anio = mes_fecha.year
                mes = mes_fecha.month
                
                total = db.session.query(func.sum(Venta.total_final))\
                    .filter(
                        extract('year', Venta.fecha_venta) == anio,
                        extract('month', Venta.fecha_venta) == mes,
                        Venta.estado == EstadoVenta.pagada
                    ).scalar() or 0
                
                ventas_mensuales_labels.append(mes_fecha.strftime('%b %Y'))
                ventas_mensuales_datos.append(float(total))
            
            # ============================================
            # 6. ÚLTIMAS 5 VENTAS
            # ============================================
            ultimas_ventas = db.session.query(Venta)\
                .filter(Venta.estado == EstadoVenta.pagada)\
                .order_by(Venta.fecha_venta.desc())\
                .limit(5).all()
            
            # ============================================
            # RENDERIZAR TEMPLATE
            # ============================================
            return self.render_template(
                'dashboard.html',
                # KPIs
                ventas_mes=f"{float(ventas_mes):,.2f}",
                ventas_hoy=f"{float(ventas_hoy):,.2f}",
                clientes_activos=clientes_activos,
                total_productos=total_productos,
                pedidos_pendientes=pedidos_pendientes,
                stock_bajo=stock_bajo,
                total_ventas=total_ventas,
                # Gráficas
                labels_ventas=labels_ventas,
                datos_ventas=datos_ventas,
                formas_pago_labels=formas_pago_labels,
                formas_pago_datos=formas_pago_datos,
                top_productos_labels=top_productos_labels,
                top_productos_data=top_productos_data,
                ventas_mensuales_labels=ventas_mensuales_labels,
                ventas_mensuales_datos=ventas_mensuales_datos,
                # Datos adicionales
                ultimas_ventas=ultimas_ventas,
                fecha_actual=hoy.strftime('%d de %B de %Y')
            )
            
        except Exception as e:
            # Si hay error, mostrar dashboard con datos vacíos
            import traceback
            traceback.print_exc()
            
            return self.render_template(
                'dashboard.html',
                ventas_mes="0.00",
                ventas_hoy="0.00",
                clientes_activos=0,
                total_productos=0,
                pedidos_pendientes=0,
                stock_bajo=0,
                total_ventas=0,
                labels_ventas=[],
                datos_ventas=[],
                formas_pago_labels=[],
                formas_pago_datos=[],
                top_productos_labels=[],
                top_productos_data=[],
                ventas_mensuales_labels=[],
                ventas_mensuales_datos=[],
                ultimas_ventas=[],
                fecha_actual=datetime.utcnow().strftime('%d de %B de %Y'),
                error=str(e)
            )


# NO registrar aquí, se hace desde __init__.py