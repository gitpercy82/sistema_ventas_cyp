from flask_appbuilder import expose, BaseView
from flask_appbuilder.security.decorators import has_access
from flask import request, send_file, flash, redirect, url_for
from app import appbuilder, db
from app.services.pdf_service import PDFService
from app.models.ventas import Venta, EstadoVenta
from app.models.compras import Pedido
from app.models.clientes import Cliente
from app.models.proveedores import Proveedor
from app.models.productos import Producto
from app.models.cotizaciones import Cotizacion
from app.models.reportes import Reporte
from flask_login import current_user
from datetime import datetime


class ReportesView(BaseView):
    route_base = '/reportes'
    default_view = 'reportes'
    
    @expose('/')
    @has_access
    def reportes(self):
        """Página principal de reportes"""
        return self.render_template(
            'reportes/index.html',
            tipos_reporte=[
                {'id': 'ventas', 'nombre': 'Ventas', 'icon': 'fa-shopping-cart', 'color': 'primary'},
                {'id': 'compras', 'nombre': 'Compras/Pedidos', 'icon': 'fa-truck', 'color': 'success'},
                {'id': 'clientes', 'nombre': 'Clientes', 'icon': 'fa-users', 'color': 'info'},
                {'id': 'proveedores', 'nombre': 'Proveedores', 'icon': 'fa-truck-loading', 'color': 'warning'},
                {'id': 'productos', 'nombre': 'Productos', 'icon': 'fa-box', 'color': 'danger'},
                {'id': 'cotizaciones', 'nombre': 'Cotizaciones', 'icon': 'fa-file-text', 'color': 'secondary'},
                {'id': 'inventario', 'nombre': 'Inventario', 'icon': 'fa-boxes', 'color': 'dark'},
            ]
        )
    
    @expose('/generar/<tipo>', methods=['GET', 'POST'])
    @has_access
    def generar(self, tipo):
        """Genera el reporte PDF según el tipo"""
        try:
            fecha_desde = request.args.get('fecha_desde')
            fecha_hasta = request.args.get('fecha_hasta')
            
            # Obtener datos según tipo
            if tipo == 'ventas':
                query = db.session.query(Venta)
                if fecha_desde:
                    query = query.filter(Venta.fecha_venta >= fecha_desde)
                if fecha_hasta:
                    query = query.filter(Venta.fecha_venta <= fecha_hasta)
                datos = query.all()
                titulo = "Reporte de Ventas"
                
            elif tipo == 'compras':
                query = db.session.query(Pedido)
                if fecha_desde:
                    query = query.filter(Pedido.fecha_pedido >= fecha_desde)
                if fecha_hasta:
                    query = query.filter(Pedido.fecha_pedido <= fecha_hasta)
                datos = query.all()
                titulo = "Reporte de Compras"
                
            elif tipo == 'clientes':
                datos = db.session.query(Cliente).all()
                titulo = "Reporte de Clientes"
                
            elif tipo == 'proveedores':
                datos = db.session.query(Proveedor).all()
                titulo = "Reporte de Proveedores"
                
            elif tipo == 'productos':
                datos = db.session.query(Producto).all()
                titulo = "Reporte de Productos"
                
            elif tipo == 'cotizaciones':
                datos = db.session.query(Cotizacion).all()
                titulo = "Reporte de Cotizaciones"
                
            else:
                flash('Tipo de reporte no válido', 'danger')
                return redirect(url_for('ReportesView.reportes'))
            
            # Generar PDF
            pdf_buffer = PDFService.generar_reporte(
                tipo=tipo,
                datos=datos,
                titulo=titulo,
                usuario=current_user.username
            )
            
            # Registrar en bitácora de reportes
            reporte = Reporte(
                id_usuario=current_user.id,
                tipo_reporte=tipo,
                nombre_reporte=titulo,
                formato='PDF',
                fecha_generacion=datetime.utcnow(),
                parametros_utilizados=f"desde={fecha_desde}, hasta={fecha_hasta}",
                descripcion=f"Generado por {current_user.username}"
            )
            db.session.add(reporte)
            db.session.commit()
            
            # Retornar PDF como descarga
            nombre_archivo = f"{tipo}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
            return send_file(
                pdf_buffer,
                as_attachment=True,
                download_name=nombre_archivo,
                mimetype='application/pdf'
            )
            
        except Exception as e:
            db.session.rollback()
            flash(f'Error al generar reporte: {str(e)}', 'danger')
            return redirect(url_for('ReportesView.reportes'))


appbuilder.add_view(
    ReportesView,
    "Reportes PDF",
    icon="fa-file-pdf",
    category="Reportes"
)