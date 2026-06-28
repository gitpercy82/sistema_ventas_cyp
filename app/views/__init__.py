from flask import Flask
from flask_appbuilder import AppBuilder, SQLA
from flask_migrate import Migrate
from app.config import Config

db = SQLA()
migrate = Migrate()
appbuilder = AppBuilder()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    db.init_app(app)
    migrate.init_app(app, db.instance)
    appbuilder.init_app(app, db.session)
    
    # Registrar vistas
    from app.views.dashboard import DashboardView
    from app.views.ventas_view import VentaModelView, CotizacionModelView
    from app.views.compras_view import PedidoModelView
    from app.views.clientes_view import ClienteModelView
    from app.views.productos_view import ProductoModelView
    
    appbuilder.add_view(DashboardView, "Dashboard", icon="fa-dashboard", category="Principal")
    appbuilder.add_view(VentaModelView, "Ventas", icon="fa-shopping-cart", category="Operaciones")
    appbuilder.add_view(CotizacionModelView, "Cotizaciones", icon="fa-file-text", category="Operaciones")
    appbuilder.add_view(PedidoModelView, "Pedidos", icon="fa-truck", category="Compras")
    appbuilder.add_view(ClienteModelView, "Clientes", icon="fa-users", category="Maestros")
    appbuilder.add_view(ProductoModelView, "Productos", icon="fa-box", category="Maestros")
    
    return app