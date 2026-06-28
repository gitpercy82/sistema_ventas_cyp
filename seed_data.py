from app import create_app, db
from app.models.clientes import Cliente
from app.models.productos import Producto, CategoriaProducto
from app.models.proveedores import Proveedor
from app.models.inventario import Almacen, Inventario
from app.models.ventas import Venta, DetalleVenta, FormaPago, EstadoVenta
from app.models.compras import Pedido, DetallePedido, EstadoPedido
from werkzeug.security import generate_password_hash
from flask_appbuilder.security.sqla.models import User, Role
from datetime import datetime, timedelta
import random


def seed():
    """Carga datos iniciales en la base de datos"""
    app = create_app()
    with app.app_context():
        # Crear todas las tablas
        db.create_all()
        print("✅ Tablas creadas correctamente")
        
        # ============================================
        # 1. ROLES (usando los de FAB)
        # ============================================
        roles_data = ['Admin', 'Supervisor', 'Usuario']
        for rol_nombre in roles_data:
            if not db.session.query(Role).filter_by(name=rol_nombre).first():
                db.session.add(Role(name=rol_nombre))
        db.session.commit()
        print("✅ Roles creados")
        
        # ============================================
        # 2. USUARIO ADMIN por defecto
        # ============================================
        if not db.session.query(User).filter_by(username='admin').first():
            admin_role = db.session.query(Role).filter_by(name='Admin').first()
            admin = User(
                username='admin',
                first_name='Administrador',
                last_name='Sistema',
                email='admin@ventas.com',
                password=generate_password_hash('admin123'),
                active=True
            )
            admin.roles.append(admin_role)
            db.session.add(admin)
            db.session.commit()
            print("✅ Usuario admin creado (admin / admin123)")
        
        # ============================================
        # 3. CATEGORÍAS DE PRODUCTOS
        # ============================================
        categorias_data = ['Electrónica', 'Ropa', 'Alimentos', 'Hogar', 'Oficina']
        categorias_creadas = []
        for nombre in categorias_data:
            cat = db.session.query(CategoriaProducto).filter_by(nombre_categoria=nombre).first()
            if not cat:
                cat = CategoriaProducto(nombre_categoria=nombre, descripcion=f'Categoría de {nombre.lower()}')
                db.session.add(cat)
                db.session.flush()
            categorias_creadas.append(cat)
        db.session.commit()
        print("✅ Categorías creadas")
        
        # ============================================
        # 4. CLIENTES (5 registros)
        # ============================================
        clientes_data = [
            ('natural', 'Juan Pérez Mamani', '1234567', 'juan.perez@mail.com', '70011122', 'Av. América 123', 'La Paz'),
            ('juridico', 'Comercial Andina SRL', '123456789', 'andina@comercial.com', '44455566', 'Calle Comercio 456', 'Cochabamba'),
            ('natural', 'María López Flores', '7654321', 'maria.lopez@mail.com', '70033344', 'Zona Sur 789', 'Santa Cruz'),
            ('juridico', 'Distribuidora del Valle', '987654321', 'valle@distribuidora.com', '44477788', 'Av. Principal 321', 'El Alto'),
            ('natural', 'Carlos Rojas Silva', '9998887', 'carlos.rojas@mail.com', '70099900', 'Calle 5 de Agosto 654', 'Oruro'),
        ]
        for tipo, nombre, doc, correo, tel, dir, ciudad in clientes_data:
            if not db.session.query(Cliente).filter_by(documento=doc).first():
                from app.models.clientes import TipoCliente
                db.session.add(Cliente(
                    tipo_cliente=TipoCliente[('juridico' if tipo == 'juridico' else 'natural')],
                    nombres_razon_social=nombre,
                    documento=doc,
                    correo=correo,
                    telefono_principal=tel,
                    direccion=dir,
                    ciudad=ciudad,
                    pais='Bolivia',
                    limite_credito=10000.00 if tipo == 'juridico' else 5000.00
                ))
        db.session.commit()
        print("✅ 5 Clientes creados")
        
        # ============================================
        # 5. PROVEEDORES (5 registros)
        # ============================================
        proveedores_data = [
            ('Distribuidora Andina SRL', '1234567890', 'Juan Mamani', 'Gerente', 'andina@mail.com', '44455566', '70011122', 'Av. Principal 123', 'La Paz', '30 días'),
            ('Comercial del Valle', '9876543210', 'María López', 'Vendedor', 'valle@mail.com', '44477788', '70033344', 'Calle Comercio 456', 'Cochabamba', '15 días'),
            ('Importadora Global', '5556667778', 'Carlos Rojas', 'Director', 'global@mail.com', '44499900', '70055566', 'Zona Industrial 789', 'Santa Cruz', 'Contado'),
            ('TecnoSuministros', '1112223334', 'Ana García', 'Representante', 'tecno@mail.com', '44411122', '70077788', 'Parque Tecnológico 321', 'La Paz', '45 días'),
            ('Alimentos Premium', '9998887776', 'Pedro Sánchez', 'Jefe Ventas', 'premium@mail.com', '44433344', '70099900', 'Mercado Central 654', 'El Alto', '7 días'),
        ]
        for rs, nit, nc, cc, co, tel, cel, dir, ciu, cond in proveedores_data:
            if not db.session.query(Proveedor).filter_by(nit=nit).first():
                db.session.add(Proveedor(
                    razon_social=rs, nit=nit, nombre_contacto=nc,
                    cargo_contacto=cc, correo=co, telefono=tel,
                    celular=cel, direccion=dir, ciudad=ciu,
                    departamento=ciu, condiciones_pago=cond,
                    plazo_entrega=15
                ))
        db.session.commit()
        print("✅ 5 Proveedores creados")
        
        # ============================================
        # 6. PRODUCTOS (5 registros)
        # ============================================
        productos_data = [
            ('P001', 'Laptop HP 15"', 'Laptop 8GB RAM 256GB SSD', 1, 'unidad', 5500.00, 5200.00),
            ('P002', 'Mouse Inalámbrico', 'Mouse ergonómico Logitech', 1, 'unidad', 120.00, 100.00),
            ('P003', 'Camiseta Algodón', 'Talla M varios colores', 2, 'unidad', 85.00, 70.00),
            ('P004', 'Arroz 5kg', 'Arroz premium grano largo', 3, 'bolsa', 45.00, 38.00),
            ('P005', 'Silla Oficina', 'Silla ergonómica giratoria', 4, 'unidad', 850.00, 750.00),
        ]
        productos_creados = []
        for cod, nom, desc, cat_idx, um, precio, precio_may in productos_data:
            prod = db.session.query(Producto).filter_by(codigo_producto=cod).first()
            if not prod:
                prod = Producto(
                    codigo_producto=cod, nombre_producto=nom,
                    descripcion=desc, id_categoria=categorias_creadas[cat_idx - 1].id,
                    unidad_medida=um, precio_venta=precio,
                    precio_mayorista=precio_may, impuesto_aplicable=13.00
                )
                db.session.add(prod)
                db.session.flush()
            productos_creados.append(prod)
        db.session.commit()
        print("✅ 5 Productos creados")
        
        # ============================================
        # 7. ALMACENES (3 registros)
        # ============================================
        almacenes_data = [
            ('Bodega Central', 'Av. Industrial #100', 'Roberto Mamani'),
            ('Tienda Norte', 'Calle 5 de Agosto #250', 'Lucía Fernández'),
            ('Almacén Sur', 'Zona Sur Km 5', 'Miguel Torres'),
        ]
        almacenes_creados = []
        for nom, ubi, resp in almacenes_data:
            alm = db.session.query(Almacen).filter_by(nombre_almacen=nom).first()
            if not alm:
                alm = Almacen(nombre_almacen=nom, ubicacion=ubi, responsable=resp)
                db.session.add(alm)
                db.session.flush()
            almacenes_creados.append(alm)
        db.session.commit()
        print("✅ 3 Almacenes creados")
        
        # ============================================
        # 8. INVENTARIO (5 productos en bodega central)
        # ============================================
        almacen_central = almacenes_creados[0]
        for i, prod in enumerate(productos_creados):
            inv = db.session.query(Inventario).filter_by(
                id_producto=prod.id, id_almacen=almacen_central.id
            ).first()
            if not inv:
                db.session.add(Inventario(
                    id_producto=prod.id,
                    id_almacen=almacen_central.id,
                    cantidad_actual=50 + (i * 10),
                    stock_minimo=10,
                    stock_maximo=200,
                    punto_reorden=20,
                    costo_promedio=float(prod.precio_venta) * 0.7
                ))
        db.session.commit()
        print("✅ Inventario inicial creado")
        
        # ============================================
        # 9. VENTAS DE EJEMPLO (5 ventas)
        # ============================================
        clientes = db.session.query(Cliente).limit(5).all()
        admin_user = db.session.query(User).filter_by(username='admin').first()
        
        for i in range(5):
            codigo = f'V-2026-{str(i+1).zfill(4)}'
            if not db.session.query(Venta).filter_by(codigo_venta=codigo).first():
                cliente = clientes[i % len(clientes)]
                subtotal = 1000 + (i * 500)
                impuesto = subtotal * 0.13
                total = subtotal + impuesto
                
                venta = Venta(
                    codigo_venta=codigo,
                    id_cliente=cliente.id,
                    id_usuario=admin_user.id,
                    id_almacen=almacen_central.id,
                    fecha_venta=datetime.utcnow() - timedelta(days=i),
                    forma_pago=FormaPago.contado,
                    subtotal=subtotal,
                    impuesto=impuesto,
                    descuento=0.00,
                    total_final=total,
                    estado=EstadoVenta.pagada
                )
                db.session.add(venta)
                db.session.flush()
                
                # Detalle de venta
                prod = productos_creados[i % len(productos_creados)]
                db.session.add(DetalleVenta(
                    id_venta=venta.id,
                    id_producto=prod.id,
                    cantidad=2,
                    precio_unitario=prod.precio_venta,
                    descuento_item=0.00,
                    subtotal_item=prod.precio_venta * 2
                ))
        db.session.commit()
        print("✅ 5 Ventas de ejemplo creadas")
        
        # ============================================
        # 10. PEDIDOS DE EJEMPLO (3 pedidos)
        # ============================================
        proveedores = db.session.query(Proveedor).limit(3).all()
        for i in range(3):
            codigo = f'P-2026-{str(i+1).zfill(4)}'
            if not db.session.query(Pedido).filter_by(codigo_pedido=codigo).first():
                proveedor = proveedores[i % len(proveedores)]
                subtotal = 2000 + (i * 1000)
                impuesto = subtotal * 0.13
                total = subtotal + impuesto
                
                pedido = Pedido(
                    codigo_pedido=codigo,
                    id_proveedor=proveedor.id,
                    id_usuario=admin_user.id,
                    fecha_pedido=datetime.utcnow() - timedelta(days=i*2),
                    fecha_entrega_estimada=datetime.utcnow() + timedelta(days=15),
                    condiciones_pago='30 días',
                    subtotal=subtotal,
                    impuesto=impuesto,
                    total_pedido=total,
                    estado=EstadoPedido.pendiente
                )
                db.session.add(pedido)
                db.session.flush()
                
                # Detalle de pedido
                prod = productos_creados[i % len(productos_creados)]
                db.session.add(DetallePedido(
                    id_pedido=pedido.id,
                    id_producto=prod.id,
                    cantidad=10,
                    precio_compra_unitario=float(prod.precio_venta) * 0.7,
                    subtotal_item=float(prod.precio_venta) * 0.7 * 10
                ))
        db.session.commit()
        print("✅ 3 Pedidos de ejemplo creados")
        
        print("\n" + "="*50)
        print("🎉 SEED DATA COMPLETADO EXITOSAMENTE")
        print("="*50)
        print("📊 Resumen:")
        print(f"   - Roles: {len(roles_data)}")
        print(f"   - Usuarios admin: 1")
        print(f"   - Categorías: {len(categorias_data)}")
        print(f"   - Clientes: {len(clientes_data)}")
        print(f"   - Proveedores: {len(proveedores_data)}")
        print(f"   - Productos: {len(productos_data)}")
        print(f"   - Almacenes: {len(almacenes_data)}")
        print(f"   - Ventas: 5")
        print(f"   - Pedidos: 3")
        print("\n🔐 Credenciales de acceso:")
        print("   Usuario: admin")
        print("   Contraseña: admin123")
        print("="*50)


if __name__ == '__main__':
    seed()