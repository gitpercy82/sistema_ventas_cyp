from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, cm
from reportlab.platypus import (
    SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, 
    Image, PageBreak, HRFlowable
)
from reportlab.lib.enums import TA_CENTER, TA_RIGHT, TA_LEFT
from io import BytesIO
from datetime import datetime
import os


class PDFService:
    """Servicio para generar reportes PDF profesionales"""
    
    @staticmethod
    def generar_reporte(tipo, datos, titulo, usuario):
        """Genera un reporte PDF genérico según el tipo"""
        buffer = BytesIO()
        doc = SimpleDocTemplate(
            buffer,
            pagesize=A4,
            rightMargin=50,
            leftMargin=50,
            topMargin=60,
            bottomMargin=60
        )
        
        styles = getSampleStyleSheet()
        elements = []
        
        # ============================================
        # ENCABEZADO CON LOGO
        # ============================================
        logo_path = 'app/static/img/logo.png'
        if os.path.exists(logo_path):
            try:
                logo = Image(logo_path, width=1.5*inch, height=1*inch)
                elements.append(logo)
            except:
                pass
        
        # Título del reporte
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=20,
            textColor=colors.HexColor('#667eea'),
            spaceAfter=12,
            alignment=TA_CENTER
        )
        elements.append(Paragraph(titulo, title_style))
        elements.append(Spacer(1, 0.2*inch))
        
        # Información del reporte
        info_style = ParagraphStyle(
            'Info',
            parent=styles['Normal'],
            fontSize=10,
            textColor=colors.grey,
            alignment=TA_CENTER
        )
        elements.append(Paragraph(
            f"Generado por: {usuario} | Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M')}",
            info_style
        ))
        elements.append(Paragraph(
            f"Total de registros: {len(datos)}",
            info_style
        ))
        elements.append(Spacer(1, 0.3*inch))
        elements.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#667eea')))
        elements.append(Spacer(1, 0.3*inch))
        
        # ============================================
        # TABLA DE DATOS SEGÚN TIPO
        # ============================================
        if tipo == 'ventas':
            data = [['Código', 'Fecha', 'Cliente', 'Forma Pago', 'Total', 'Estado']]
            for v in datos:
                data.append([
                    v.codigo_venta,
                    v.fecha_venta.strftime('%d/%m/%Y') if v.fecha_venta else '',
                    v.cliente.nombres_razon_social[:30] if v.cliente else 'N/A',
                    v.forma_pago.value if v.forma_pago else '',
                    f'Bs {float(v.total_final):,.2f}',
                    v.estado.value if v.estado else ''
                ])
            col_widths = [1.2*inch, 1*inch, 2*inch, 1*inch, 1*inch, 0.8*inch]
            
        elif tipo == 'compras':
            data = [['Código', 'Fecha', 'Proveedor', 'Total', 'Estado']]
            for p in datos:
                data.append([
                    p.codigo_pedido,
                    p.fecha_pedido.strftime('%d/%m/%Y') if p.fecha_pedido else '',
                    p.proveedor.razon_social[:35] if p.proveedor else 'N/A',
                    f'Bs {float(p.total_pedido):,.2f}',
                    p.estado.value if p.estado else ''
                ])
            col_widths = [1.3*inch, 1*inch, 2.5*inch, 1.2*inch, 1*inch]
            
        elif tipo == 'clientes':
            data = [['Documento', 'Nombre', 'Teléfono', 'Email', 'Ciudad']]
            for c in datos:
                data.append([
                    c.documento,
                    c.nombres_razon_social[:35],
                    c.telefono_principal,
                    c.correo[:25] if c.correo else '',
                    c.ciudad or ''
                ])
            col_widths = [1*inch, 2.2*inch, 1*inch, 1.8*inch, 1*inch]
            
        elif tipo == 'proveedores':
            data = [['NIT', 'Razón Social', 'Contacto', 'Teléfono', 'Ciudad']]
            for p in datos:
                data.append([
                    p.nit,
                    p.razon_social[:35],
                    p.nombre_contacto[:20] if p.nombre_contacto else '',
                    p.telefono,
                    p.ciudad or ''
                ])
            col_widths = [1*inch, 2.2*inch, 1.5*inch, 1*inch, 1.3*inch]
            
        elif tipo == 'productos':
            data = [['Código', 'Producto', 'Categoría', 'Precio', 'Estado']]
            for p in datos:
                data.append([
                    p.codigo_producto,
                    p.nombre_producto[:30],
                    p.categoria.nombre_categoria[:15] if p.categoria else 'N/A',
                    f'Bs {float(p.precio_venta):,.2f}',
                    p.estado or ''
                ])
            col_widths = [1*inch, 2*inch, 1.3*inch, 1*inch, 1.7*inch]
            
        elif tipo == 'cotizaciones':
            data = [['Código', 'Fecha', 'Cliente', 'Total', 'Estado']]
            for c in datos:
                data.append([
                    c.codigo_cotizacion,
                    c.fecha_emision.strftime('%d/%m/%Y') if c.fecha_emision else '',
                    c.cliente.nombres_razon_social[:30] if c.cliente else 'N/A',
                    f'Bs {float(c.total_estimado):,.2f}',
                    c.estado.value if c.estado else ''
                ])
            col_widths = [1.3*inch, 1*inch, 2.2*inch, 1.2*inch, 1.3*inch]
        else:
            data = [['ID', 'Descripción']]
            col_widths = [1*inch, 6*inch]
        
        # ============================================
        # ESTILO DE LA TABLA
        # ============================================
        table = Table(data, colWidths=col_widths, repeatRows=1)
        table.setStyle(TableStyle([
            # Encabezado
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#667eea')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 9),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
            ('TOPPADDING', (0, 0), (-1, 0), 10),
            ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
            
            # Cuerpo
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 8),
            ('TOPPADDING', (0, 1), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 1), (-1, -1), 6),
            ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
            
            # Filas alternas
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), 
             [colors.white, colors.HexColor('#f5f7fb')]),
            
            # Bordes
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#e0e0e0')),
            ('BOX', (0, 0), (-1, -1), 1, colors.HexColor('#667eea')),
        ]))
        
        elements.append(table)
        
        # ============================================
        # PIE DE PÁGINA
        # ============================================
        elements.append(Spacer(1, 0.5*inch))
        footer_style = ParagraphStyle(
            'Footer',
            parent=styles['Normal'],
            fontSize=8,
            textColor=colors.grey,
            alignment=TA_CENTER
        )
        elements.append(HRFlowable(width="100%", thickness=1, color=colors.grey))
        elements.append(Spacer(1, 0.1*inch))
        elements.append(Paragraph(
            "Ventas C&P - Sistema de Gestión Comercial | Documento generado automáticamente",
            footer_style
        ))
        
        # Construir PDF
        doc.build(elements)
        buffer.seek(0)
        return buffer