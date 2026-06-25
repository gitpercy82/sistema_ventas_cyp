from flask_appbuilder import BaseView, expose
from flask_appbuilder.security.decorators import has_access
from flask import request, Response
from app import db
from app.models.transacciones import Venta, Factura
from sqlalchemy import func
from datetime import datetime
import csv
import io

class ReportesView(BaseView):
    default_view = 'index'
    
    @expose('/')
    @has_access
    def index(self):
        return self.render_template('reportes/index.html')

    @expose('/ventas_pdf')
    @has_access
    def ventas_pdf(self):
        fecha_inicio = request.args.get('fecha_inicio')
        fecha_fin = request.args.get('fecha_fin')
        
        query = db.session.query(Venta)
        if fecha_inicio:
            query = query.filter(Venta.fecha_venta >= fecha_inicio)
        if fecha_fin:
            query = query.filter(Venta.fecha_venta <= fecha_fin)
        
        ventas = query.all()
        
        return self.render_template('reportes/ventas_pdf.html', ventas=ventas)

    @expose('/ventas_csv')
    @has_access
    def ventas_csv(self):
        ventas = db.session.query(Venta).all()
        
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(['Código', 'Cliente', 'Fecha', 'Total', 'Estado'])
        
        for v in ventas:
            writer.writerow([
                v.codigo_venta, 
                v.cliente.nombres_razon_social if v.cliente else 'N/A',
                v.fecha_venta, 
                v.total_final, 
                v.estado
            ])
        
        output.seek(0)
        return Response(
            output.getvalue(),
            mimetype='text/csv',
            headers={'Content-Disposition': 'attachment;filename=ventas.csv'}
        )