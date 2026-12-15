import tkinter as tk
from tkinter import ttk, messagebox


class PosVentaView(tk.Frame):
    """Ventana de Nueva Venta (Multi-producto) con selección de Talla, Color y Modalidad (Entrega física / Despacho)."""

    def __init__(self, parent):
        super().__init__(parent, bg="#FFFFFF")
        self.controller = None
        self.products_data = []
        self.tallas_data = []
        self.colores_data = []
        self.cart_items = []
        self.tienda_map = {}
        self.cliente_map = {}
        self.taller_map = {}
        self.coleccion_map = {}
        self._prod_display_map = {}
        self._talla_map = {}
        self._color_map = {}
        self._syncing_qty = False

        self._build_ui()

    def set_controller(self, controller):
        self.controller = controller
        self.refresh_data()

    def refresh_data(self):
        if self.controller:
            self.controller.load_pos_catalogs()

    def _build_ui(self):
        top_util = tk.Frame(self, bg="#FFFFFF", padx=28, pady=6)
        top_util.pack(fill="x")
        tk.Button(
            top_util,
            text="↻ Actualizar datos",
            bg="#F1F5F9",
            fg="#1E293B",
            font=("Segoe UI", 8, "bold"),
            relief="solid",
            bd=1,
            padx=8,
            pady=2,
            command=self.refresh_data,
        ).pack(side="right")

        canvas = tk.Canvas(self, bg="#FFFFFF", highlightthickness=0)
        v_scroll = ttk.Scrollbar(self, orient="vertical", command=canvas.yview)
        self.body = tk.Frame(canvas, bg="#FFFFFF")

        self.body.bind("<Configure>", lambda _e: canvas.configure(scrollregion=canvas.bbox("all")))
        win_id = canvas.create_window((0, 0), window=self.body, anchor="nw")
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(win_id, width=e.width))
        canvas.configure(yscrollcommand=v_scroll.set)

        canvas.pack(side="left", fill="both", expand=True)
        v_scroll.pack(side="right", fill="y")

        container = tk.Frame(self.body, bg="#FFFFFF")
        container.pack(fill="both", expand=True, padx=32, pady=(4, 24))

        tk.Label(
            container,
            text="🛒 Nueva Venta (Multi-producto)",
            bg="#FFFFFF",
            fg="#111827",
            font=("Segoe UI", 16, "bold"),
        ).pack(anchor="w", pady=(0, 12))

        tk.Label(container, text="Cliente", bg="#FFFFFF", fg="#111827", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(2, 4))
        self.cb_cliente = ttk.Combobox(container, state="readonly", font=("Segoe UI", 10), width=52)
        self.cb_cliente.pack(anchor="w", ipady=3)

        rel_row = tk.Frame(container, bg="#FFFFFF")
        rel_row.pack(fill="x", pady=(10, 6))

        def make_mini_field(parent_f, lbl_txt, widget_fn):
            box = tk.Frame(parent_f, bg="#FFFFFF")
            box.pack(side="left", padx=(0, 12), pady=2)
            tk.Label(box, text=lbl_txt, bg="#FFFFFF", fg="#374151", font=("Segoe UI", 8, "bold")).pack(anchor="w")
            w = widget_fn(box)
            w.pack(anchor="w", ipady=1)
            return w

        self.cb_tienda = make_mini_field(
            rel_row, "Tienda", lambda p: ttk.Combobox(p, state="readonly", font=("Segoe UI", 9), width=22)
        )
        self.ent_vendedor = make_mini_field(
            rel_row, "Vendedor", lambda p: tk.Entry(p, font=("Segoe UI", 9), relief="solid", bd=1, width=20)
        )
        self.ent_vendedor.insert(0, "Vendedor Mostrador")

        self.cb_pago = make_mini_field(
            rel_row,
            "Forma de Pago",
            lambda p: ttk.Combobox(
                p,
                values=["Efectivo", "Tarjeta Crédito", "Tarjeta Débito", "Nequi", "Transferencia"],
                font=("Segoe UI", 9),
                width=18,
            ),
        )
        self.cb_pago.set("Efectivo")

        self.cb_taller = make_mini_field(
            rel_row, "Taller (Orden)", lambda p: ttk.Combobox(p, state="readonly", font=("Segoe UI", 9), width=20)
        )
        self.cb_coleccion = make_mini_field(
            rel_row, "Colección (Orden)", lambda p: ttk.Combobox(p, state="readonly", font=("Segoe UI", 9), width=20)
        )

        self.entrega_row = tk.Frame(container, bg="#FFFFFF")
        self.entrega_row.pack(fill="x", pady=(8, 4))
        tk.Label(self.entrega_row, text="Modalidad de Entrega:", bg="#FFFFFF", fg="#111827", font=("Segoe UI", 9, "bold")).pack(side="left", padx=(0, 12))

        self.tipo_entrega_var = tk.StringVar(value="Entrega física")
        for opt in ("Entrega física", "Despacho"):
            tk.Radiobutton(
                self.entrega_row,
                text=opt,
                variable=self.tipo_entrega_var,
                value=opt,
                bg="#FFFFFF",
                fg="#1E293B",
                font=("Segoe UI", 9, "bold"),
                command=self._toggle_despacho_panel,
            ).pack(side="left", padx=(0, 14))

        self.despacho_frame = tk.LabelFrame(
            container,
            text="Datos del Despacho a Domicilio",
            bg="#F8FAFC",
            fg="#1B365D",
            font=("Segoe UI", 9, "bold"),
            padx=12,
            pady=8,
        )

        d_grid = tk.Frame(self.despacho_frame, bg="#F8FAFC")
        d_grid.pack(fill="x")

        def make_desp_input(row_i, col_i, lbl_txt, default_val="", width=28):
            cell = tk.Frame(d_grid, bg="#F8FAFC")
            cell.grid(row=row_i, column=col_i, sticky="w", padx=(0, 14), pady=3)
            tk.Label(cell, text=lbl_txt, bg="#F8FAFC", fg="#334155", font=("Segoe UI", 8, "bold")).pack(anchor="w")
            ent = tk.Entry(cell, font=("Segoe UI", 9), relief="solid", bd=1, width=width)
            if default_val:
                ent.insert(0, default_val)
            ent.pack(anchor="w", ipady=2)
            return ent

        self.ent_desp_direccion = make_desp_input(0, 0, "Dirección (*)", width=36)
        self.ent_desp_pais = make_desp_input(0, 1, "País (*)", default_val="Colombia", width=20)
        self.ent_desp_depto = make_desp_input(0, 2, "Departamento (*)", default_val="Antioquia", width=22)
        self.ent_desp_ciudad = make_desp_input(1, 0, "Ciudad (*)", default_val="Medellín", width=26)
        self.ent_desp_telefono = make_desp_input(1, 1, "Teléfono (*)", width=20)
        self.ent_desp_obs = make_desp_input(1, 2, "Observación", width=34)

        tk.Frame(container, bg="#CBD5E1", height=1).pack(fill="x", pady=12)

        tk.Label(container, text="Producto", bg="#FFFFFF", fg="#111827", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(2, 4))
        self.cb_producto = ttk.Combobox(container, state="readonly", font=("Segoe UI", 10), width=52)
        self.cb_producto.pack(anchor="w", ipady=3)
        self.cb_producto.bind("<<ComboboxSelected>>", self._on_product_changed)

        tc_row = tk.Frame(container, bg="#FFFFFF")
        tc_row.pack(anchor="w", pady=(10, 2))

        t_box = tk.Frame(tc_row, bg="#FFFFFF")
        t_box.pack(side="left", padx=(0, 16))
        tk.Label(t_box, text="Talla", bg="#FFFFFF", fg="#111827", font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 3))
        self.cb_talla = ttk.Combobox(t_box, state="readonly", font=("Segoe UI", 10), width=18)
        self.cb_talla.pack(anchor="w", ipady=2)

        c_box = tk.Frame(tc_row, bg="#FFFFFF")
        c_box.pack(side="left")
        tk.Label(c_box, text="Color", bg="#FFFFFF", fg="#111827", font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 3))
        self.cb_color = ttk.Combobox(c_box, state="readonly", font=("Segoe UI", 10), width=22)
        self.cb_color.pack(anchor="w", ipady=2)

        tk.Label(container, text="Cantidad", bg="#FFFFFF", fg="#111827", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(12, 6))
        qty_row = tk.Frame(container, bg="#FFFFFF")
        qty_row.pack(anchor="w", fill="x")

        style = ttk.Style()
        style.configure("Pos.Horizontal.TScale", background="#FFFFFF")

        self.qty_scale_var = tk.DoubleVar(value=1.0)
        self.qty_scale = ttk.Scale(
            qty_row,
            from_=1,
            to=20,
            orient="horizontal",
            length=300,
            variable=self.qty_scale_var,
            style="Pos.Horizontal.TScale",
            command=self._on_scale_change,
        )
        self.qty_scale.pack(side="left", padx=(0, 22))

        self.lbl_qty_num = tk.Label(qty_row, text="1", bg="#FFFFFF", fg="#111827", font=("Segoe UI", 10), width=4, anchor="center")
        self.lbl_qty_num.pack(side="left", padx=(0, 14))

        self.qty_entry_var = tk.StringVar(value="1")
        self.qty_entry = tk.Entry(
            qty_row,
            textvariable=self.qty_entry_var,
            font=("Segoe UI", 10),
            bg="#F1F5F9",
            fg="#111827",
            relief="solid",
            bd=1,
            width=12,
        )
        self.qty_entry.pack(side="left", ipady=4)
        self.qty_entry.bind("<KeyRelease>", self._on_entry_change)

        self.lbl_item_subtotal = tk.Label(
            container,
            text="Subtotal ítem: $0  |  Estado inicial: pendiente de pago",
            bg="#FFFFFF",
            fg="#1E293B",
            font=("Segoe UI", 10, "bold"),
        )
        self.lbl_item_subtotal.pack(anchor="w", pady=(12, 10))

        btns_row = tk.Frame(container, bg="#FFFFFF")
        btns_row.pack(anchor="w", pady=(0, 16))

        tk.Button(
            btns_row,
            text="Agregar al Pedido",
            bg="#00BCD4",
            activebackground="#0097A7",
            fg="white",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=22,
            pady=8,
            cursor="hand2",
            command=self._add_to_pedido,
        ).pack(side="left", padx=(0, 8))

        tk.Button(
            btns_row,
            text="Vaciar Carrito",
            bg="#FF9800",
            activebackground="#F57C00",
            fg="white",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=24,
            pady=8,
            cursor="hand2",
            command=self._clear_cart,
        ).pack(side="left")

        tk.Label(
            container,
            text="📦 Productos en el Pedido Actual",
            bg="#FFFFFF",
            fg="#111827",
            font=("Segoe UI", 11, "bold"),
        ).pack(anchor="w", pady=(4, 8))

        self.lbl_empty_cart = tk.Label(
            container,
            text="Aún no has agregado productos a este pedido.",
            bg="#FFFFFF",
            fg="#6B7280",
            font=("Segoe UI", 9, "italic"),
        )
        self.lbl_empty_cart.pack(anchor="w", pady=(0, 8))

        cart_cols = ("producto", "talla", "color", "cantidad", "precio", "estado", "subtotal")
        self.cart_tree = ttk.Treeview(container, columns=cart_cols, show="headings", height=5, selectmode="browse")
        for col_id, title_txt, w in [
            ("producto", "Producto", 220),
            ("talla", "Talla", 65),
            ("color", "Color", 80),
            ("cantidad", "Cant.", 60),
            ("precio", "Precio Unit.", 100),
            ("estado", "Estado", 130),
            ("subtotal", "Subtotal", 110),
        ]:
            self.cart_tree.heading(col_id, text=title_txt)
            self.cart_tree.column(col_id, width=w, anchor="w")

        tk.Label(container, text="Total del Pedido", bg="#FFFFFF", fg="#111827", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(12, 4))
        self.lbl_total_pedido = tk.Label(container, text="$0", bg="#FFFFFF", fg="#374151", font=("Segoe UI", 12, "bold"))
        self.lbl_total_pedido.pack(anchor="w", pady=(0, 12))

        self.gen_factura_var = tk.BooleanVar(value=True)
        tk.Checkbutton(
            container,
            text="Generar Factura en base de datos y abrir PDF (con Cliente, Despacho y Detalles de la Orden)",
            variable=self.gen_factura_var,
            bg="#FFFFFF",
            fg="#374151",
            font=("Segoe UI", 8, "bold"),
        ).pack(anchor="w", pady=(0, 8))

        tk.Button(
            container,
            text="Registrar Pedido Completo",
            bg="#4CAF50",
            activebackground="#388E3C",
            fg="white",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=20,
            pady=10,
            cursor="hand2",
            command=self._on_submit_order,
        ).pack(anchor="w")

    def _toggle_despacho_panel(self):
        if self.tipo_entrega_var.get() == "Despacho":
            self.despacho_frame.pack(fill="x", pady=(4, 6), after=self.entrega_row)
        else:
            self.despacho_frame.pack_forget()

    @staticmethod
    def _fmt_cop(val: float) -> str:
        return f"${val:,.0f}"

    def set_catalogs(self, products, tiendas, clientes, talleres, colecciones, tallas=None, colores=None):
        self.products_data = products or []
        self.tallas_data = tallas or []
        self.colores_data = colores or []

        self._prod_display_map = {}
        p_labels = []
        for p in self.products_data:
            precio = float(p.get("precio") or 0)
            stock = p.get("stock") if p.get("stock") is not None else 0
            disp = f"{p.get('codigo', '')} - {p.get('prenda', 'Producto')} ({self._fmt_cop(precio)}) [Disp: {stock}]".strip(" -")
            p_labels.append(disp)
            self._prod_display_map[disp] = p

        self.cb_producto["values"] = p_labels
        if p_labels and self.cb_producto.get() not in self._prod_display_map:
            self.cb_producto.set(p_labels[0])

        self._talla_map = {}
        talla_labels = []
        for t in self.tallas_data:
            lbl = f"{t['id_talla']} - {t['nombre_talla']}"
            talla_labels.append(lbl)
            self._talla_map[lbl] = (t["id_talla"], t["nombre_talla"])
        self.cb_talla["values"] = talla_labels
        if talla_labels and self.cb_talla.get() not in self._talla_map:
            self.cb_talla.set(talla_labels[0])

        self._color_map = {}
        color_labels = []
        for c in self.colores_data:
            lbl = f"{c['id_color']} - {c['nombre_color']}"
            color_labels.append(lbl)
            self._color_map[lbl] = (c["id_color"], c["nombre_color"])
        self.cb_color["values"] = color_labels
        if color_labels and self.cb_color.get() not in self._color_map:
            self.cb_color.set(color_labels[0])

        self._on_product_changed()

        self.tienda_map = {}
        t_vals = []
        for t in tiendas or []:
            lbl = f"{t.get('nombre') or ''} ({t.get('ubicacion') or t.get('codigo') or t['id_tienda']})".strip()
            t_vals.append(lbl)
            self.tienda_map[lbl] = t["id_tienda"]
        self.cb_tienda["values"] = t_vals
        if t_vals and self.cb_tienda.get() not in self.tienda_map:
            self.cb_tienda.set(t_vals[0])

        self.cliente_map = {}
        c_vals = []
        for c in clientes or []:
            doc = f" - {c['documento']}" if c.get("documento") else ""
            lbl = f"{c.get('nombre') or 'Cliente'}{doc} [ID {c['id_cliente']}]"
            c_vals.append(lbl)
            self.cliente_map[lbl] = c["id_cliente"]
        self.cb_cliente["values"] = c_vals
        if c_vals and self.cb_cliente.get() not in self.cliente_map:
            self.cb_cliente.set(c_vals[0])

        self.taller_map = {}
        tal_vals = []
        for tal in talleres or []:
            lbl = f"{tal.get('nombre') or ''} [ID {tal['id_taller']}]".strip()
            tal_vals.append(lbl)
            self.taller_map[lbl] = tal["id_taller"]
        self.cb_taller["values"] = tal_vals
        if tal_vals and self.cb_taller.get() not in self.taller_map:
            self.cb_taller.set(tal_vals[0])

        self.coleccion_map = {}
        col_vals = []
        for col in colecciones or []:
            lbl = f"{col.get('nombre') or ''} [ID {col['id_coleccion']}]".strip()
            col_vals.append(lbl)
            self.coleccion_map[lbl] = col["id_coleccion"]
        self.cb_coleccion["values"] = col_vals
        if col_vals and self.cb_coleccion.get() not in self.coleccion_map:
            self.cb_coleccion.set(col_vals[0])

    def _get_selected_product(self):
        return self._prod_display_map.get(self.cb_producto.get())

    def _get_current_qty(self) -> int:
        try:
            q = int(float(self.qty_entry_var.get().strip() or "1"))
            return max(q, 1)
        except ValueError:
            return 1

    def _on_scale_change(self, val):
        if self._syncing_qty:
            return
        self._syncing_qty = True
        try:
            q = max(int(round(float(val))), 1)
            self.lbl_qty_num.config(text=str(q))
            self.qty_entry_var.set(str(q))
            self._update_item_subtotal()
        finally:
            self._syncing_qty = False

    def _on_entry_change(self, _event=None):
        if self._syncing_qty:
            return
        raw = self.qty_entry_var.get().strip()
        if not raw:
            self._update_item_subtotal(qty_override=0)
            return
        try:
            q = max(int(raw), 1)
        except ValueError:
            return
        self._syncing_qty = True
        try:
            max_scale = max(float(self.qty_scale.cget("to")), float(q))
            self.qty_scale.configure(to=max_scale)
            self.qty_scale_var.set(float(q))
            self.lbl_qty_num.config(text=str(q))
            self._update_item_subtotal(qty_override=q)
        finally:
            self._syncing_qty = False

    def _on_product_changed(self, _event=None):
        prod = self._get_selected_product()
        max_stock = 20
        if prod and prod.get("stock") is not None:
            max_stock = max(int(prod["stock"]), 1)
        self.qty_scale.configure(to=max_stock)
        if self._get_current_qty() > max_stock:
            self._syncing_qty = True
            self.qty_scale_var.set(float(max_stock))
            self.qty_entry_var.set(str(max_stock))
            self.lbl_qty_num.config(text=str(max_stock))
            self._syncing_qty = False

        if prod:
            if prod.get("id_talla"):
                for lbl, (tid, _) in self._talla_map.items():
                    if str(tid) == str(prod["id_talla"]):
                        self.cb_talla.set(lbl)
                        break
            if prod.get("id_color"):
                for lbl, (cid, _) in self._color_map.items():
                    if str(cid) == str(prod["id_color"]):
                        self.cb_color.set(lbl)
                        break
        self._update_item_subtotal()

    def _update_item_subtotal(self, qty_override=None):
        prod = self._get_selected_product()
        precio = float(prod.get("precio") or 0) if prod else 0.0
        q = self._get_current_qty() if qty_override is None else qty_override
        sub = precio * q
        self.lbl_item_subtotal.config(text=f"Subtotal ítem: {self._fmt_cop(sub)}  |  Estado inicial: pendiente de pago")

    def _add_to_pedido(self):
        prod = self._get_selected_product()
        if not prod:
            messagebox.showwarning("Aviso", "Seleccione un producto válido.", parent=self)
            return
        talla_info = self._talla_map.get(self.cb_talla.get())
        color_info = self._color_map.get(self.cb_color.get())
        if not talla_info or not color_info:
            messagebox.showwarning("Aviso", "Seleccione talla y color para el producto.", parent=self)
            return

        try:
            cant = int(self.qty_entry_var.get().strip())
            if cant <= 0:
                raise ValueError("La cantidad debe ser mayor que 0.")
        except ValueError:
            messagebox.showerror("Error", "Ingrese una cantidad entera válida mayor que 0.", parent=self)
            return

        stock = prod.get("stock")
        if stock is not None and cant > int(stock):
            messagebox.showwarning("Stock insuficiente", f"Solo hay {stock} unidades disponibles.", parent=self)
            return

        id_talla, nombre_talla = talla_info
        id_color, nombre_color = color_info
        precio = float(prod.get("precio") or 0)
        subtotal = round(precio * cant, 2)

        self.cart_items.append({
            "id_inventario": prod.get("id_inventario"),
            "id_prenda": prod.get("id_prenda"),
            "codigo": prod.get("codigo"),
            "id_talla": id_talla,
            "id_color": id_color,
            "prenda": prod.get("prenda"),
            "talla": nombre_talla,
            "color": nombre_color,
            "cantidad": cant,
            "precio_unitario": precio,
            "descuento": 0.0,
            "estado": "pendiente de pago",
            "subtotal": subtotal,
        })
        self._refresh_cart_ui()

    def _clear_cart(self):
        self.cart_items.clear()
        self._refresh_cart_ui()

    def _refresh_cart_ui(self):
        for item in self.cart_tree.get_children():
            self.cart_tree.delete(item)

        if not self.cart_items:
            self.cart_tree.pack_forget()
            self.lbl_empty_cart.pack(anchor="w", pady=(0, 8))
            self.lbl_total_pedido.config(text="$0")
            return

        self.lbl_empty_cart.pack_forget()
        self.cart_tree.pack(fill="x", pady=(0, 6))

        total_pedido = 0.0
        for it in self.cart_items:
            sub = float(it["subtotal"])
            total_pedido += sub
            self.cart_tree.insert(
                "",
                tk.END,
                values=(
                    it["prenda"],
                    it["talla"],
                    it["color"],
                    it["cantidad"],
                    self._fmt_cop(float(it["precio_unitario"])),
                    it["estado"],
                    self._fmt_cop(sub),
                ),
            )
        self.lbl_total_pedido.config(text=self._fmt_cop(total_pedido))

    def _on_submit_order(self):
        if not self.controller:
            return
        es_despacho = self.tipo_entrega_var.get() == "Despacho"
        despacho_data = None
        if es_despacho:
            despacho_data = {
                "direccion": self.ent_desp_direccion.get().strip(),
                "pais": self.ent_desp_pais.get().strip() or "Colombia",
                "departamento": self.ent_desp_depto.get().strip(),
                "ciudad": self.ent_desp_ciudad.get().strip(),
                "telefono": self.ent_desp_telefono.get().strip(),
                "observacion": self.ent_desp_obs.get().strip(),
            }
        try:
            self.controller.process_sale(
                cart_items=list(self.cart_items),
                id_tienda=self.tienda_map.get(self.cb_tienda.get()),
                id_cliente=self.cliente_map.get(self.cb_cliente.get()),
                vendedor=self.ent_vendedor.get().strip(),
                forma_pago=self.cb_pago.get().strip() or "Efectivo",
                id_taller=self.taller_map.get(self.cb_taller.get()),
                id_coleccion=self.coleccion_map.get(self.cb_coleccion.get()),
                generar_factura=self.gen_factura_var.get(),
                es_despacho=es_despacho,
                despacho_data=despacho_data,
            )
        except Exception as e:
            messagebox.showerror("Error al registrar pedido", str(e), parent=self)
