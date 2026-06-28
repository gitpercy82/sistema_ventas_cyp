from flask_appbuilder import expose, BaseView
from flask_appbuilder.security.decorators import has_access
from flask import jsonify, request
from sqlalchemy import func, extract, and_
from datetime import datetime, timedelta
from app import appbuilder, db
from app.models.ventas import Venta, DetalleVenta, EstadoVenta
from app.models.compras import Pedido, DetallePedido, EstadoPedido
from app.models.productos import Producto
from app.models.clientes import Cliente
from app.models.usuarios import UsuarioExtendido
from flask_appbuilder.security.sqla.models import User, Role


class GraficasView(BaseView):
    route_base = '/graficas'
    default_view = 'avanzadas'

    @expose('/')
    @has_access
    def avanzadas(self):
        return self.render_template('graficas/avanzadas.html')

    @expose('/api/ventas-rango')
    @has_access
    def api_ventas_rango(self):
        try:
            fecha_desde = request.args.get('desde', (datetime.utcnow() - timedelta(days=30)).strftime('%Y-%m-%d'))
            fecha_hasta = request.args.get('hasta', datetime.utcnow().strftime('%Y-%m-%d'))
            
            desde = datetime.strptime(fecha_desde, '%Y-%m-%d')
            hasta = datetime.strptime(fecha_hasta, '%Y-%m-%d') + timedelta(days=1)
            
            ventas = db.session.query(
                func.date(Venta.fecha_venta).label('fecha'),
                func.sum(Venta.total_final).label('total')
            ).filter(
                and_(Venta.fecha_venta >= desde, Venta.fecha_venta < hasta, Venta.estado == EstadoVenta.pagada)
            ).group_by(func.date(Venta.fecha_venta)).order_by('fecha').all()
            
            labels = [v.fecha.strftime('%d/%m/%Y') for v in ventas]
            datos = [float(v.total) for v in ventas]
            
            return jsonify({'success': True, 'labels': labels, 'datos': datos})
        except Exception as e:
            return jsonify({'success': False, 'error': str(e)}), 500

    @expose('/api/productos-top')
    @has_access
    def api_productos_top(self):
        try:
            mas_vendidos = db.session.query(
                Producto.nombre_producto,
                func.sum(DetalleVenta.cantidad)
            ).join(DetalleVenta, DetalleVenta.id_producto == Producto.id)\
             .join(Venta, DetalleVenta.id_venta == Venta.id)\
             .filter(Venta.estado == EstadoVenta.pagada)\
             .group_by(Producto.id, Producto.nombre_producto)\
             .order_by(func.sum(DetalleVenta.cantidad).desc()).limit(5).all()
            
            menos_vendidos = db.session.query(
                Producto.nombre_producto,
                func.coalesce(func.sum(DetalleVenta.cantidad), 0)
            ).outerjoin(DetalleVenta, DetalleVenta.id_producto == Producto.id)\
             .group_by(Producto.id, Producto.nombre_producto)\
             .order_by(func.sum(DetalleVenta.cantidad).asc()).limit(5).all()
            
            return jsonify({
                'success': True,
                'mas_vendidos': [{'producto': p[0], 'cantidad': float(p[1])} for p in mas_vendidos],
                'menos_vendidos': [{'producto': p[0], 'cantidad': float(p[1])} for p in menos_vendidos]
            })
        except Exception as e:
            return jsonify({'success': False, 'error': str(e)}), 500

    @expose('/api/usuarios-roles')
    @has_access
    def api_usuarios_roles(self):
        try:
            # Usuarios por rol
            usuarios_por_rol = db.session.query(
                Role.name, func.count(User.id)
            ).join(User.roles).group_by(Role.name).all()
            
            # Ventas por usuario (vendedores)
            ventas_por_usuario = db.session.query(
                User.first_name, User.last_name,
                func.count(Venta.id), func.coalesce(func.sum(Venta.total_final), 0)
            ).join(Venta, Venta.id_usuario == User.id)\
             .filter(Venta.estado == EstadoVenta.pagada)\
             .group_by(User.id, User.first_name, User.last_name)\
             .order_by(func.sum(Venta.total_final).desc()).limit(5).all()
            
            return jsonify({
                'success': True,
                'usuarios_por_rol': [{'rol': r[0], 'cantidad': r[1]} for r in usuarios_por_rol],
                'ventas_por_usuario': [
                    {'nombre': f"{u[0]} {u[1]}", 'ventas': int(u[2]), 'total': float(u[3])} 
                    for u in ventas_por_usuario
                ]
            })
        except Exception as e:
            return jsonify({'success': False, 'error': str(e)}), 500

appbuilder.add_view(GraficasView, "Gráficas Avanzadas", icon="fa-chart-pie", category="Reportes")