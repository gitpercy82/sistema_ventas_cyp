# ============================================================
# PARCHE CRÍTICO: Corregir bug de get_bind() en FAB + FSA
# ============================================================
from flask_sqlalchemy import SignallingSession

_original_get_bind = SignallingSession.get_bind

def _patched_get_bind(self, mapper=None, clause=None, **kwargs):
    return _original_get_bind(self, mapper=mapper, clause=clause)

SignallingSession.get_bind = _patched_get_bind
# ============================================================

from flask import Flask
from flask_appbuilder import AppBuilder
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from app.config import Config

db = SQLAlchemy()
migrate = Migrate()
appbuilder = AppBuilder()


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    db.init_app(app)
    migrate.init_app(app, db, render_as_batch=True)
    
    with app.app_context():
        # 1. Importar TODOS los modelos
        from app.models import usuarios, clientes, productos, proveedores
        from app.models import inventario, cotizaciones, ventas, compras
        from app.models import pagos, bitacora, reportes, producto_proveedor
        
        # 2. Crear tablas
        db.create_all()
        
        # 3. Inicializar AppBuilder
        appbuilder.init_app(app, db.session)
        
        # 4. Importar vistas
        from app.views import dashboard
        from app.views import ventas_view
        from app.views import compras_view
        from app.views import clientes_view
        from app.views import productos_view
        from app.views import proveedores_view
        from app.views import inventario_view
        from app.views import reportes_view
        from app.views import ai_view
        from app.views import producto_proveedor_view
        from app.views import graficas_view
        
        # 5. Configurar PERMISOS POR ROL
        _setup_roles_permissions()
        
        # 6. Registrar Dashboard
        from app.views.dashboard import DashboardView
        appbuilder.add_view(
            DashboardView, "Dashboard",
            icon="fa-dashboard", category="Principal"
        )
    
    # ============================================
    # ENFOQUE B: Inyectar CSS moderno
    # ============================================
    @app.context_processor
    def inject_modern_css():
        return {'use_modern_css': True}
    
    return app


def _setup_roles_permissions():
    """Configura los roles básicos del sistema"""
    from flask_appbuilder.security.sqla.models import Role, PermissionView
    
    sm = appbuilder.sm
    
    # 1. CREAR ROLES SI NO EXISTEN
    roles_necesarios = ['Admin', 'Supervisor', 'Usuario']
    
    for nombre_rol in roles_necesarios:
        rol = sm.find_role(nombre_rol)
        if not rol:
            sm.add_role(nombre_rol)
            print(f"✅ Rol '{nombre_rol}' creado")
        else:
            print(f"✅ Rol '{nombre_rol}' ya existe")
    
    # 2. ASIGNAR PERMISOS AL ROL SUPERVISOR
    supervisor_role = sm.find_role('Supervisor')
    
    vistas_seguridad = [
        'UserModelView', 'RoleModelView', 'PermissionViewModelView',
        'ViewMenuModelView', 'PermissionModelView', 'ActionModelView',
        'RegisterUserModelView', 'UserInfoEditView'
    ]
    
    # Obtener todos los PermissionView de la BD
    session = sm.get_session
    all_perm_views = session.query(PermissionView).all()
    
    permisos_agregados = 0
    for pv in all_perm_views:
        view_name = pv.view_menu.name
        if view_name not in vistas_seguridad:
            if pv not in supervisor_role.permissions:
                sm.add_permission_role(supervisor_role, pv)
                permisos_agregados += 1
    
    print(f"✅ Supervisor: {permisos_agregados} permisos asignados")
    
    # 3. ASIGNAR PERMISOS AL ROL USUARIO
    usuario_role = sm.find_role('Usuario')
    
    acciones_usuario = ['can_list', 'can_show', 'can_add', 'can_download', 'menu']
    
    vistas_usuario = [
        'DashboardView',
        'VentaModelView', 'CotizacionModelView',
        'ClienteModelView', 'ProductoModelView',
        'ProveedorModelView', 'CategoriaProductoModelView',
        'InventarioModelView', 'AlmacenModelView',
        'ReportesView', 'AIView', 'GraficasView'
    ]
    
    permisos_usuario = 0
    for pv in all_perm_views:
        view_name = pv.view_menu.name
        action_name = pv.permission.name
        
        if view_name in vistas_usuario and action_name in acciones_usuario:
            if pv not in usuario_role.permissions:
                sm.add_permission_role(usuario_role, pv)
                permisos_usuario += 1
    
    print(f"✅ Usuario: {permisos_usuario} permisos asignados")
    
    session.commit()
    print("✅ Permisos de roles configurados correctamente")