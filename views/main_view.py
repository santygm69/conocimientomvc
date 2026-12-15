import tkinter as tk
from tkinter import ttk
from views.pos_venta_view import PosVentaView
from controllers.pos_venta_controller import PosVentaController
from views.nuevo_producto_view import NuevoProductoView
from views.despachos_view import DespachoView
from controllers.despachos_controller import DespachoController
from views.disenadores_view import DisenadorView
from controllers.disenadores_controller import DisenadorController
from views.materiales_view import MaterialView
from controllers.materiales_controller import MaterialController
from views.tallas_view import TallaView
from controllers.tallas_controller import TallaController
from views.colores_view import ColorView
from controllers.colores_controller import ColorController
from views.talleres_view import TallerView
from controllers.talleres_controller import TallerController
from views.tiendas_view import TiendaView
from controllers.tiendas_controller import TiendaController
from views.clientes_view import ClienteView
from controllers.clientes_controller import ClienteController
from views.colecciones_view import ColeccionView
from controllers.colecciones_controller import ColeccionController
from views.prendas_view import PrendaView
from controllers.prendas_controller import PrendaController
from views.prenda_material_view import PrendaMaterialView
from controllers.prenda_material_controller import PrendaMaterialController
from views.prenda_talla_view import PrendaTallaView
from controllers.prenda_talla_controller import PrendaTallaController
from views.prenda_color_view import PrendaColorView
from controllers.prenda_color_controller import PrendaColorController
from views.patrones_view import PatronView
from controllers.patrones_controller import PatronController
from views.ordenes_produccion_view import OrdenProduccionView
from controllers.ordenes_produccion_controller import OrdenProduccionController
from views.detalle_orden_view import DetalleOrdenView
from controllers.detalle_orden_controller import DetalleOrdenController
from views.control_calidad_view import ControlCalidadView
from controllers.control_calidad_controller import ControlCalidadController
from views.inventario_tienda_view import InventarioTiendaView
from controllers.inventario_tienda_controller import InventarioTiendaController
from views.ventas_view import VentaView
from controllers.ventas_controller import VentaController
from views.detalle_venta_view import DetalleVentaView
from controllers.detalle_venta_controller import DetalleVentaController
from views.materialesauditoria_view import MaterialesAuditoriaView
from controllers.materialesauditoria_controller import MaterialesAuditoriaController
from views.factura_view import FacturaView
from controllers.factura_controller import FacturaController
from views.reportes_view import ReporteView
from controllers.reportes_controller import ReporteController
from views.assets_view import AssetView
from controllers.assets_controller import AssetController
from views.assetsprenda_view import AssetsPrendaView
from controllers.assetsprenda_controller import AssetsPrendaController
from views.historialreportes_view import HistorialReporteView
from controllers.historialreportes_controller import HistorialReporteController


MENU_STRUCTURE = {
    "Ventas": [
        ("Punto de Venta", "pos_venta"),
        ("Venta", "ventas"),
        ("Detalle de la Venta", "detalle_venta"),
        ("Despachos", "despachos"),
        ("Órdenes de Producción", "ordenes_produccion"),
        ("Detalle Orden", "detalle_orden"),
        ("Factura", "factura"),
    ],
    "Cliente": [
        ("Cliente", "clientes"),
    ],
    "Tiendas": [
        ("Tienda", "tiendas"),
    ],
    "Productos": [
        ("Nuevo Producto", "nuevo_producto"),
        ("Producto", "prendas"),
        ("Diseñador", "disenadores"),
        ("Material", "materiales"),
        ("Talla", "tallas"),
        ("Color", "colores"),
        ("Talleres", "talleres"),
        ("Colección", "colecciones"),
        ("Prenda", "prendas"),
        ("Prenda Material", "prenda_material"),
        ("Prenda Talla", "prenda_talla"),
        ("Prenda Color", "prenda_color"),
        ("Prenda Taller", "ordenes_produccion"),
        ("Prenda Colección", "colecciones"),
        ("Patrones", "patrones"),
    ],
    "General": [
        ("Inventario", "inventario_tienda"),
        ("Auditoría de Material", "materialesauditoria"),
        ("Control Calidad", "control_calidad"),
        ("Reporte", "reportes"),
        ("Asset", "assets"),
        ("Assets-Prenda", "assetsprenda"),
        ("Historial Reporte", "historialreportes"),
    ],
}


class MainView:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("DBventasRopaNathala - Sistema Integral de Gestión MVC")
        self.root.geometry("1380x780")
        self.root.minsize(1120, 660)

        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        self.views_by_key = {}
        self.active_category = tk.StringVar(value="Ventas")
        self.active_view_title = tk.StringVar(value="Ventas > Punto de Venta")

        # 1. Barra de menú nativa superior (Ventas, Cliente, Tiendas, Productos, General)
        menubar = tk.Menu(self.root)
        for cat_name, items in MENU_STRUCTURE.items():
            sub_menu = tk.Menu(menubar, tearoff=0)
            for item_label, view_key in items:
                sub_menu.add_command(
                    label=item_label,
                    command=lambda c=cat_name, l=item_label, k=view_key: self.show_view(k, f"{c} > {l}", c),
                )
            menubar.add_cascade(label=cat_name, menu=sub_menu)
        self.root.config(menu=menubar)

        # 2. Barra visual de categorías y sub-opciones habilitadas dinámicamente
        top_nav = tk.Frame(self.root, bg="#1B365D", padx=12, pady=6)
        top_nav.pack(fill="x")

        tk.Label(
            top_nav,
            text="ROPA NATHALA",
            bg="#1B365D",
            fg="white",
            font=("Segoe UI", 10, "bold"),
        ).pack(side="left", padx=(0, 18))

        self.cat_buttons = {}
        for cat_name in MENU_STRUCTURE:
            btn = tk.Button(
                top_nav,
                text=cat_name,
                bg="#2C5282",
                fg="white",
                activebackground="#3182CE",
                activeforeground="white",
                font=("Segoe UI", 9, "bold"),
                relief="flat",
                padx=14,
                pady=4,
                cursor="hand2",
                command=lambda c=cat_name: self.select_category(c),
            )
            btn.pack(side="left", padx=3)
            self.cat_buttons[cat_name] = btn

        tk.Label(
            top_nav,
            textvariable=self.active_view_title,
            bg="#1B365D",
            fg="#BEE3F8",
            font=("Segoe UI", 9, "bold"),
        ).pack(side="right", padx=8)

        # Sub-barra de botones habilitados según la categoría activa
        self.sub_nav = tk.Frame(self.root, bg="#EDF2F7", padx=12, pady=5)
        self.sub_nav.pack(fill="x")

        # Contenedor principal de vistas
        self.content_area = tk.Frame(self.root, bg="#FFFFFF")
        self.content_area.pack(fill="both", expand=True)

        self._register_views()
        self.select_category("Ventas")

    def _register_views(self):
        # Vistas personalizadas (Punto de Venta y Nuevo Producto)
        pos_view = PosVentaView(self.content_area)
        pos_ctrl = PosVentaController(pos_view)
        pos_view.set_controller(pos_ctrl)
        self.views_by_key["pos_venta"] = pos_view

        nuevo_prod_view = NuevoProductoView(self.content_area)
        self.views_by_key["nuevo_producto"] = nuevo_prod_view

        # Vistas CRUD MVC
        crud_specs = [
            ("despachos", DespachoView, DespachoController),
            ("disenadores", DisenadorView, DisenadorController),
            ("materiales", MaterialView, MaterialController),
            ("tallas", TallaView, TallaController),
            ("colores", ColorView, ColorController),
            ("talleres", TallerView, TallerController),
            ("tiendas", TiendaView, TiendaController),
            ("clientes", ClienteView, ClienteController),
            ("colecciones", ColeccionView, ColeccionController),
            ("prendas", PrendaView, PrendaController),
            ("prenda_material", PrendaMaterialView, PrendaMaterialController),
            ("prenda_talla", PrendaTallaView, PrendaTallaController),
            ("prenda_color", PrendaColorView, PrendaColorController),
            ("patrones", PatronView, PatronController),
            ("ordenes_produccion", OrdenProduccionView, OrdenProduccionController),
            ("detalle_orden", DetalleOrdenView, DetalleOrdenController),
            ("control_calidad", ControlCalidadView, ControlCalidadController),
            ("inventario_tienda", InventarioTiendaView, InventarioTiendaController),
            ("ventas", VentaView, VentaController),
            ("detalle_venta", DetalleVentaView, DetalleVentaController),
            ("materialesauditoria", MaterialesAuditoriaView, MaterialesAuditoriaController),
            ("factura", FacturaView, FacturaController),
            ("reportes", ReporteView, ReporteController),
            ("assets", AssetView, AssetController),
            ("assetsprenda", AssetsPrendaView, AssetsPrendaController),
            ("historialreportes", HistorialReporteView, HistorialReporteController),
        ]

        for key, view_cls, controller_cls in crud_specs:
            v = view_cls(self.content_area)
            c = controller_cls(v)
            v.set_controller(c)
            self.views_by_key[key] = v

    def select_category(self, cat_name: str):
        self.active_category.set(cat_name)
        for c, btn in self.cat_buttons.items():
            btn.configure(bg="#00BCD4" if c == cat_name else "#2C5282")

        for child in self.sub_nav.winfo_children():
            child.destroy()

        items = MENU_STRUCTURE.get(cat_name, [])
        for item_label, view_key in items:
            tk.Button(
                self.sub_nav,
                text=item_label,
                bg="#FFFFFF",
                fg="#1E293B",
                activebackground="#CBD5E1",
                font=("Segoe UI", 8, "bold"),
                relief="solid",
                bd=1,
                padx=9,
                pady=3,
                cursor="hand2",
                command=lambda c=cat_name, l=item_label, k=view_key: self.show_view(k, f"{c} > {l}", c),
            ).pack(side="left", padx=2, pady=1)

        if items:
            first_label, first_key = items[0]
            self.show_view(first_key, f"{cat_name} > {first_label}", cat_name, rebuild_sub=False)

    def show_view(self, view_key: str, breadcrumb: str, cat_name: str = None, rebuild_sub: bool = True):
        if cat_name and rebuild_sub and self.active_category.get() != cat_name:
            self.active_category.set(cat_name)
            for c, btn in self.cat_buttons.items():
                btn.configure(bg="#00BCD4" if c == cat_name else "#2C5282")
            for child in self.sub_nav.winfo_children():
                child.destroy()
            for item_label, vk in MENU_STRUCTURE.get(cat_name, []):
                tk.Button(
                    self.sub_nav,
                    text=item_label,
                    bg="#FFFFFF",
                    fg="#1E293B",
                    activebackground="#CBD5E1",
                    font=("Segoe UI", 8, "bold"),
                    relief="solid",
                    bd=1,
                    padx=9,
                    pady=3,
                    cursor="hand2",
                    command=lambda c=cat_name, l=item_label, k=vk: self.show_view(k, f"{c} > {l}", c),
                ).pack(side="left", padx=2, pady=1)

        for v in self.views_by_key.values():
            v.pack_forget()

        target = self.views_by_key.get(view_key)
        if target:
            target.pack(fill="both", expand=True)
            self.active_view_title.set(breadcrumb)
            if hasattr(target, "refresh_fk_options"):
                target.refresh_fk_options()
            if hasattr(target, "refresh_data"):
                target.refresh_data()
