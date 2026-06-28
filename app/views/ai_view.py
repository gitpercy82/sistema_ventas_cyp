from flask_appbuilder import expose, BaseView
from flask_appbuilder.security.decorators import has_access
from flask import jsonify
from sqlalchemy import func
from datetime import datetime, timedelta
from app import appbuilder, db
from app.models.ventas import Venta, DetalleVenta, EstadoVenta
from app.models.compras import Pedido, EstadoPedido
from app.models.productos import Producto
from app.models.clientes import Cliente
from app.services.ai_service import AIService


class AIView(BaseView):
    route_base = '/ai'
    default_view = 'pronosticos'
    
    @expose('/')
    @has_access
    def pronosticos(self):
        return self.render_template('ai/pronosticos.html')
    
    @expose('/api/pronosticos/ventas')
    @has_access
    def api_pronosticos_ventas(self):
        try:
            hoy = datetime.utcnow()
            datos_ventas = []
            for i in range(29, -1, -1):
                dia = hoy - timedelta(days=i)
                total = db.session.query(func.sum(Venta.total_final))\
                    .filter(func.date(Venta.fecha_venta) == dia.date(), Venta.estado == EstadoVenta.pagada)\
                    .scalar() or 0
                datos_ventas.append({'fecha': dia.strftime('%d/%m'), 'total': float(total)})
            
            top_productos = db.session.query(Producto.nombre_producto, func.sum(DetalleVenta.cantidad))\
                .join(DetalleVenta, DetalleVenta.id_producto == Producto.id)\
                .join(Venta, DetalleVenta.id_venta == Venta.id)\
                .filter(Venta.estado == EstadoVenta.pagada)\
                .group_by(Producto.id, Producto.nombre_producto)\
                .order_by(func.sum(DetalleVenta.cantidad).desc()).limit(5).all()
            
            top_productos_data = [{'producto': p[0], 'cantidad': float(p[1])} for p in top_productos]
            
            formas_pago = db.session.query(Venta.forma_pago, func.sum(Venta.total_final))\
                .filter(Venta.estado == EstadoVenta.pagada).group_by(Venta.forma_pago).all()
            formas_pago_data = [{'forma': fp[0].value, 'total': float(fp[1])} for fp in formas_pago]
            
            ai = AIService()
            pronos = ai.generar_pronosticos_ventas(datos_ventas, top_productos_data, formas_pago_data)
            
            return jsonify({
                'success': True,
                'pronosticos': pronos,
                'modelo_ia': ai.modelo_activo or 'Fallback (predefinido)',
                'datos': {'ventas_30_dias': datos_ventas, 'top_productos': top_productos_data, 'formas_pago': formas_pago_data}
            })
        except Exception as e:
            return jsonify({'success': False, 'error': str(e)}), 500
    
    @expose('/api/pronosticos/compras')
    @has_access
    def api_pronosticos_compras(self):
        try:
            pedidos = db.session.query(Pedido).order_by(Pedido.fecha_pedido.desc()).limit(10).all()
            datos_compras = [{'codigo': p.codigo_pedido, 'fecha': p.fecha_pedido.strftime('%d/%m/%Y') if p.fecha_pedido else '', 'total': float(p.total_pedido), 'estado': p.estado.value if p.estado else ''} for p in pedidos]
            
            mas_vendidos = db.session.query(Producto.nombre_producto, func.sum(DetalleVenta.cantidad))\
                .join(DetalleVenta, DetalleVenta.id_producto == Producto.id)\
                .join(Venta, DetalleVenta.id_venta == Venta.id)\
                .filter(Venta.estado == EstadoVenta.pagada)\
                .group_by(Producto.id, Producto.nombre_producto)\
                .order_by(func.sum(DetalleVenta.cantidad).desc()).limit(5).all()
            mas_vendidos_data = [{'producto': p[0], 'cantidad': float(p[1])} for p in mas_vendidos]
            
            menos_vendidos = db.session.query(Producto.nombre_producto, func.coalesce(func.sum(DetalleVenta.cantidad), 0))\
                .outerjoin(DetalleVenta, DetalleVenta.id_producto == Producto.id)\
                .group_by(Producto.id, Producto.nombre_producto)\
                .order_by(func.sum(DetalleVenta.cantidad).asc()).limit(5).all()
            menos_vendidos_data = [{'producto': p[0], 'cantidad': float(p[1])} for p in menos_vendidos]
            
            ai = AIService()
            pronos = ai.generar_pronosticos_compras(datos_compras, mas_vendidos_data, menos_vendidos_data)
            
            return jsonify({
                'success': True,
                'pronosticos': pronos,
                'modelo_ia': ai.modelo_activo or 'Fallback (predefinido)',
                'datos': {'pedidos_recientes': datos_compras, 'mas_vendidos': mas_vendidos_data, 'menos_vendidos': menos_vendidos_data}
            })
        except Exception as e:
            return jsonify({'success': False, 'error': str(e)}), 500
    
    @expose('/api/pronosticos/clientes')
    @has_access
    def api_pronosticos_clientes(self):
        try:
            total_clientes = db.session.query(func.count(Cliente.id)).scalar() or 0
            clientes_activos = db.session.query(func.count(Cliente.id)).filter(Cliente.estado == 'activo').scalar() or 0
            
            ventas_por_cliente = db.session.query(Cliente.nombres_razon_social, func.count(Venta.id), func.coalesce(func.sum(Venta.total_final), 0))\
                .outerjoin(Venta, Venta.id_cliente == Cliente.id)\
                .group_by(Cliente.id, Cliente.nombres_razon_social)\
                .order_by(func.sum(Venta.total_final).desc()).limit(10).all()
            ventas_data = [{'cliente': v[0], 'num_ventas': int(v[1]), 'total': float(v[2])} for v in ventas_por_cliente]
            
            ai = AIService()
            pronos = ai.generar_pronosticos_clientes(total_clientes, clientes_activos, ventas_data)
            
            return jsonify({
                'success': True,
                'pronosticos': pronos,
                'modelo_ia': ai.modelo_activo or 'Fallback (predefinido)',
                'datos': {'total_clientes': total_clientes, 'clientes_activos': clientes_activos, 'top_clientes': ventas_data}
            })
        except Exception as e:
            return jsonify({'success': False, 'error': str(e)}), 500

appbuilder.add_view(AIView, "Pronósticos IA", icon="fa-robot", category="Inteligencia Artificial")