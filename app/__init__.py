from flask import Flask
from flask_appbuilder import AppBuilder, SQLA
from flask_appbuilder.security.sqla.models import Role
from config import Config
import logging

logging.basicConfig(format='%(asctime)s:%(levelname)s:%(name)s:%(message)s')
logging.getLogger().setLevel(logging.DEBUG)

# 1. Crear la aplicación Flask
app = Flask(__name__)
app.config.from_object(Config)

# 2. Inicializar SQLAlchemy y AppBuilder PRIMERO
db = SQLA(app)
appbuilder = AppBuilder(app, db.session)

# 3. AHORA importar modelos (ya existe db)
from app.models import usuarios, maestros, productos, transacciones, detalles

# 4. AHORA importar vistas (ya existe db y appbuilder)
from app.views import dashboard
from app.views.usuarios import UsuarioModelView, RolModelView
from app.views.clientes import ClienteModelView
from app.views.productos import (ProductoModelView, CategoriaProductoModelView,
                                  AlmacenModelView, ProductoProveedorModelView,
                                  InventarioModelView)
from app.views.ventas import VentaModelView
from app.views.pedidos import PedidoModelView, DetallePedidoModelView
from app.views.cotizaciones import CotizacionModelView, DetalleCotizacionModelView
from app.views.reportes import ReportesView
from app.views.bitacora import BitacoraModelView

# 5. Crear tablas en la base de datos
with app.app_context():
    db.create_all()
    
    # Crear roles personalizados si no existen
    roles_necesarios = ['Admin', 'Supervisor', 'Vendedor', 'Almacen', 'Contador']
    for nombre_rol in roles_necesarios:
        existe = db.session.query(Role).filter_by(name=nombre_rol).first()
        if not existe:
            nuevo_rol = Role(name=nombre_rol)
            db.session.add(nuevo_rol)
    db.session.commit()

# 6. Registrar vistas en AppBuilder
appbuilder.add_view(dashboard.DashboardView, "Dashboard", 
                    icon="fa fa-dashboard", category="Principal")

# Administración
appbuilder.add_view(UsuarioModelView, "Usuarios",
                    icon="fa fa-users", category="Administración")
appbuilder.add_view(RolModelView, "Roles",
                    icon="fa fa-user-tag", category="Administración")
appbuilder.add_view(BitacoraModelView, "Bitácora",
                    icon="fa fa-history", category="Administración")

# Maestros
appbuilder.add_view(ClienteModelView, "Clientes",
                    icon="fa fa-user-tie", category="Maestros")
appbuilder.add_view(CategoriaProductoModelView, "Categorías",
                    icon="fa fa-tags", category="Maestros")
appbuilder.add_view(ProductoModelView, "Productos",
                    icon="fa fa-box", category="Maestros")
appbuilder.add_view(AlmacenModelView, "Almacenes",
                    icon="fa fa-warehouse", category="Maestros")
appbuilder.add_view(ProductoProveedorModelView, "Producto-Proveedor",
                    icon="fa fa-handshake", category="Maestros")

# Inventario
appbuilder.add_view(InventarioModelView, "Inventario",
                    icon="fa fa-boxes", category="Inventario")

# Transacciones
appbuilder.add_view(VentaModelView, "Ventas",
                    icon="fa fa-shopping-cart", category="Transacciones")
appbuilder.add_view(CotizacionModelView, "Cotizaciones",
                    icon="fa fa-file-invoice", category="Transacciones")
appbuilder.add_view(DetalleCotizacionModelView, "Detalle Cotizaciones",
                    icon="fa fa-list", category="Transacciones")
appbuilder.add_view(PedidoModelView, "Pedidos",
                    icon="fa fa-truck", category="Transacciones")
appbuilder.add_view(DetallePedidoModelView, "Detalle Pedidos",
                    icon="fa fa-list", category="Transacciones")

# Informes
appbuilder.add_view(ReportesView, "Reportes",
                    icon="fa fa-chart-bar", category="Informes")