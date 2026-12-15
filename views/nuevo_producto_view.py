import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os
from datetime import datetime
from models.database import Database
from utils.storage import save_product_image, get_imagenes_dir


class NuevoProductoView(tk.Frame):
    """Ventana Nuevo Producto (estilo Nueva Venta) para registrar producto y sus relaciones."""

    def __init__(self, parent):
        super().__init__(parent, bg="#FFFFFF")
        self.db = Database()
        self.materiales_agregados = []
        self._map_disenador = {}
        self._map_material = {}
        self._map_talla = {}
        self._map_color = {}
        self._map_taller = {}
        self._map_coleccion = {}
        self._build_ui()
        self.refresh_data()

    def _build_ui(self):
        top_bar = tk.Frame(self, bg="#FFFFFF", padx=28, pady=6)
        top_bar.pack(fill="x")
        tk.Button(
            top_bar,
            text="↻ Actualizar Catálogos",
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
        vsb = ttk.Scrollbar(self, orient="vertical", command=canvas.yview)
        body = tk.Frame(canvas, bg="#FFFFFF")
        body.bind("<Configure>", lambda _e: canvas.configure(scrollregion=canvas.bbox("all")))
        win_id = canvas.create_window((0, 0), window=body, anchor="nw")
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(win_id, width=e.width))
        canvas.configure(yscrollcommand=vsb.set)
        canvas.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")

        c = tk.Frame(body, bg="#FFFFFF")
        c.pack(fill="both", expand=True, padx=32, pady=(4, 24))

        tk.Label(
            c,
            text="👕 Nuevo Producto (Registro Integral)",
            bg="#FFFFFF",
            fg="#111827",
            font=("Segoe UI", 16, "bold"),
        ).pack(anchor="w", pady=(0, 12))

        grid1 = tk.Frame(c, bg="#FFFFFF")
        grid1.pack(fill="x")

        def field(parent_f, row_i, col_i, lbl, builder):
            f = tk.Frame(parent_f, bg="#FFFFFF")
            f.grid(row=row_i, column=col_i, sticky="w", padx=(0, 16), pady=4)
            tk.Label(f, text=lbl, bg="#FFFFFF", fg="#111827", font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 2))
            w = builder(f)
            w.pack(anchor="w", ipady=2)
            return w

        self.ent_codigo = field(grid1, 0, 0, "Código Producto / Prenda (*)", lambda p: tk.Entry(p, font=("Segoe UI", 10), relief="solid", bd=1, width=24))
        self.ent_nombre = field(grid1, 0, 1, "Nombre del Nuevo Producto (*)", lambda p: tk.Entry(p, font=("Segoe UI", 10), relief="solid", bd=1, width=38))
        self.ent_precio = field(grid1, 0, 2, "Precio Venta ($)", lambda p: tk.Entry(p, font=("Segoe UI", 10), relief="solid", bd=1, width=18))
        self.ent_precio.insert(0, "150000")

        self.cb_categoria = field(
            grid1, 1, 0, "Categoría (Prenda)",
            lambda p: ttk.Combobox(p, values=["Vestido", "Camisa", "Pantalón", "Chaqueta", "Blusa", "Falda", "Sudadera", "Hoodie"], font=("Segoe UI", 9), width=22)
        )
        self.cb_categoria.set("Camisa")

        self.cb_linea = field(
            grid1, 1, 1, "Línea (Prenda)",
            lambda p: ttk.Combobox(p, values=["Formal", "Casual", "Deportiva", "Ejecutiva", "Urbana"], font=("Segoe UI", 9), width=26)
        )
        self.cb_linea.set("Casual")

        self.cb_temporada = field(
            grid1, 1, 2, "Temporada (Prenda)",
            lambda p: ttk.Combobox(p, values=["Primavera-Verano", "Otoño-Invierno", "Todo el año"], font=("Segoe UI", 9), width=20)
        )
        self.cb_temporada.set("Todo el año")

        self.ent_desc = field(grid1, 2, 0, "Descripción Prenda", lambda p: tk.Entry(p, font=("Segoe UI", 9), relief="solid", bd=1, width=34))

        tk.Frame(c, bg="#CBD5E1", height=1).pack(fill="x", pady=10)

        grid2 = tk.Frame(c, bg="#FFFFFF")
        grid2.pack(fill="x")

        self.cb_disenador = field(grid2, 0, 0, "Diseñador (Seleccionar o escribir)", lambda p: ttk.Combobox(p, font=("Segoe UI", 9), width=32))
        self.cb_coleccion = field(grid2, 0, 1, "Colección / Prenda-Colección (Seleccionar o escribir)", lambda p: ttk.Combobox(p, font=("Segoe UI", 9), width=32))
        self.cb_taller = field(grid2, 0, 2, "Taller / Prenda-Taller (Seleccionar o escribir)", lambda p: ttk.Combobox(p, font=("Segoe UI", 9), width=32))

        self.cb_talla = field(grid2, 1, 0, "Talla / Prenda-Talla (Seleccionar o escribir)", lambda p: ttk.Combobox(p, font=("Segoe UI", 9), width=26))
        self.cb_color = field(grid2, 1, 1, "Color / Prenda-Color (Seleccionar o escribir)", lambda p: ttk.Combobox(p, font=("Segoe UI", 9), width=26))
        self.ent_patron = field(grid2, 1, 2, "Código Patrón (Tabla Patrones)", lambda p: tk.Entry(p, font=("Segoe UI", 9), relief="solid", bd=1, width=26))

        tk.Frame(c, bg="#CBD5E1", height=1).pack(fill="x", pady=10)


        # Imagen del nuevo producto en storage/imagenes
        img_prod_box = tk.LabelFrame(
            c,
            text="Imagen del Nuevo Producto",
            bg="#F8FAFC",
            fg="#1B365D",
            font=("Segoe UI", 9, "bold"),
            padx=12,
            pady=8,
        )
        img_prod_box.pack(fill="x", pady=(4, 10))

        img_top = tk.Frame(img_prod_box, bg="#F8FAFC")
        img_top.pack(fill="x")

        self._np_img_path = ""
        self._np_photo = None

        tk.Button(
            img_top,
            text="Guardar Imagen del Producto",
            bg="#2C5282",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            relief="flat",
            padx=14,
            pady=5,
            cursor="hand2",
            command=self._select_product_image,
        ).pack(side="left", padx=(0, 10))

        self.lbl_np_img_info = tk.Label(
            img_top,
            text="Ninguna imagen seleccionada",
            bg="#F8FAFC",
            fg="#475569",
            font=("Segoe UI", 9),
        )
        self.lbl_np_img_info.pack(side="left")

        self.lbl_np_img_preview = tk.Label(
            img_prod_box,
            text="Aquí se visualizará la imagen del nuevo producto",
            bg="#FFFFFF",
            fg="#64748B",
            font=("Segoe UI", 9, "italic"),
            relief="solid",
            bd=1,
            height=8,
        )
        self.lbl_np_img_preview.pack(fill="x", pady=(8, 0))

        tk.Label(
            c,
            text="Materiales de la Prenda (Prenda-Material — Seleccionar de tabla o escribir nuevo material)",
            bg="#FFFFFF",
            fg="#111827",
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w")

        mat_row = tk.Frame(c, bg="#FFFFFF")
        mat_row.pack(anchor="w", pady=6)

        self.cb_material = ttk.Combobox(mat_row, font=("Segoe UI", 9), width=38)
        self.cb_material.pack(side="left", padx=(0, 8), ipady=2)

        tk.Label(mat_row, text="Cantidad:", bg="#FFFFFF", font=("Segoe UI", 9, "bold")).pack(side="left")
        self.ent_mat_cant = tk.Entry(mat_row, font=("Segoe UI", 9), relief="solid", bd=1, width=10)
        self.ent_mat_cant.insert(0, "1.5")
        self.ent_mat_cant.pack(side="left", padx=6, ipady=2)

        tk.Button(
            mat_row,
            text="Agregar Material",
            bg="#00BCD4",
            activebackground="#0097A7",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            relief="flat",
            padx=16,
            pady=6,
            cursor="hand2",
            command=self._add_material,
        ).pack(side="left", padx=4)

        tk.Button(
            mat_row,
            text="Vaciar Materiales",
            bg="#FF9800",
            activebackground="#F57C00",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            relief="flat",
            padx=16,
            pady=6,
            cursor="hand2",
            command=self._clear_materials,
        ).pack(side="left")

        self.mat_tree = ttk.Treeview(c, columns=("id", "material", "cantidad"), show="headings", height=4)
        for cid, txt, w in [("id", "ID / Ref", 80), ("material", "Material", 320), ("cantidad", "Cantidad", 100)]:
            self.mat_tree.heading(cid, text=txt)
            self.mat_tree.column(cid, width=w, anchor="w")
        self.mat_tree.pack(anchor="w", pady=(4, 14))

        tk.Button(
            c,
            text="Registrar Nuevo Producto Completo",
            bg="#4CAF50",
            activebackground="#388E3C",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=22,
            pady=10,
            cursor="hand2",
            command=self._save_new_product,
        ).pack(anchor="w")

    def refresh_data(self):
        try:
            dis = self.db.execute_query("SELECT id_disenador, nombres, apellidos FROM disenadores ORDER BY id_disenador", fetch=True)
            self._map_disenador = {f"{r['id_disenador']} - {r['nombres']} {r['apellidos']}": r["id_disenador"] for r in dis}
            self.cb_disenador["values"] = list(self._map_disenador.keys())
            if self._map_disenador and not self.cb_disenador.get():
                self.cb_disenador.set(next(iter(self._map_disenador)))

            mats = self.db.execute_query("SELECT id_material, codigo, nombre FROM materiales ORDER BY id_material", fetch=True)
            self._map_material = {f"{r['id_material']} - {r['codigo']} {r['nombre']}": r["id_material"] for r in mats}
            self.cb_material["values"] = list(self._map_material.keys())
            if self._map_material and not self.cb_material.get():
                self.cb_material.set(next(iter(self._map_material)))

            tallas = self.db.execute_query("SELECT id_talla, nombre_talla FROM tallas ORDER BY id_talla", fetch=True)
            self._map_talla = {f"{r['id_talla']} - {r['nombre_talla']}": r["id_talla"] for r in tallas}
            self.cb_talla["values"] = list(self._map_talla.keys())
            if self._map_talla and not self.cb_talla.get():
                self.cb_talla.set(next(iter(self._map_talla)))

            colores = self.db.execute_query("SELECT id_color, nombre_color FROM colores ORDER BY id_color", fetch=True)
            self._map_color = {f"{r['id_color']} - {r['nombre_color']}": r["id_color"] for r in colores}
            self.cb_color["values"] = list(self._map_color.keys())
            if self._map_color and not self.cb_color.get():
                self.cb_color.set(next(iter(self._map_color)))

            talleres = self.db.execute_query("SELECT id_taller, codigo, nombre FROM talleres ORDER BY id_taller", fetch=True)
            self._map_taller = {f"{r['id_taller']} - {r['codigo']} {r['nombre']}": r["id_taller"] for r in talleres}
            self.cb_taller["values"] = list(self._map_taller.keys())
            if self._map_taller and not self.cb_taller.get():
                self.cb_taller.set(next(iter(self._map_taller)))

            cols = self.db.execute_query("SELECT id_coleccion, nombre FROM colecciones ORDER BY id_coleccion", fetch=True)
            self._map_coleccion = {f"{r['id_coleccion']} - {r['nombre']}": r["id_coleccion"] for r in cols}
            self.cb_coleccion["values"] = list(self._map_coleccion.keys())
            if self._map_coleccion and not self.cb_coleccion.get():
                self.cb_coleccion.set(next(iter(self._map_coleccion)))
        except Exception:
            pass

    def _add_material(self):
        lbl = self.cb_material.get().strip()
        if not lbl:
            messagebox.showwarning("Aviso", "Seleccione o escriba un material.", parent=self)
            return
        try:
            cant = float(self.ent_mat_cant.get().strip().replace(",", "."))
            if cant <= 0:
                raise ValueError()
        except ValueError:
            messagebox.showerror("Error", "Ingrese una cantidad numérica mayor a 0.", parent=self)
            return
        mid = self._map_material.get(lbl)
        self.materiales_agregados.append((mid, lbl, cant))
        self.mat_tree.insert("", tk.END, values=(mid or "NUEVO", lbl, cant))

    def _clear_materials(self):
        self.materiales_agregados.clear()
        for it in self.mat_tree.get_children():
            self.mat_tree.delete(it)

    def _save_new_product(self):
        codigo = self.ent_codigo.get().strip()
        nombre = self.ent_nombre.get().strip()
        if not codigo or not nombre:
            messagebox.showerror("Error", "Código y Nombre del nuevo producto son obligatorios.", parent=self)
            return
        try:
            precio = float(self.ent_precio.get().strip().replace(",", ".") or "0")
        except ValueError:
            messagebox.showerror("Error", "Precio de venta inválido.", parent=self)
            return

        dis_txt = self.cb_disenador.get().strip()
        tal_txt = self.cb_talla.get().strip()
        col_txt = self.cb_color.get().strip()
        taller_txt = self.cb_taller.get().strip()
        coleccion_txt = self.cb_coleccion.get().strip()
        cod_patron = self.ent_patron.get().strip()

        conn = self.db.get_connection()
        cur = conn.cursor()
        try:
            tag = datetime.now().strftime("%Y%m%d%H%M%S")
            today = datetime.now().strftime("%Y-%m-%d")

            # Diseñador: existente o nuevo
            id_dis = self._map_disenador.get(dis_txt)
            if not id_dis and dis_txt:
                parts = dis_txt.split(" ", 1)
                cur.execute(
                    "INSERT INTO disenadores (nombres, apellidos, estado) VALUES (%s, %s, 'Activo')",
                    (parts[0], parts[1] if len(parts) > 1 else "Nathala"),
                )
                id_dis = cur.lastrowid

            # Talla: existente o nueva
            id_tal = self._map_talla.get(tal_txt)
            nombre_talla = tal_txt.split(" - ")[-1] if " - " in tal_txt else (tal_txt or "M")
            if not id_tal and tal_txt:
                cur.execute("INSERT INTO tallas (nombre_talla) VALUES (%s)", (nombre_talla,))
                id_tal = cur.lastrowid

            # Color: existente o nuevo
            id_col = self._map_color.get(col_txt)
            nombre_color = col_txt.split(" - ")[-1] if " - " in col_txt else (col_txt or "Negro")
            if not id_col and col_txt:
                cur.execute("INSERT INTO colores (nombre_color) VALUES (%s)", (nombre_color,))
                id_col = cur.lastrowid

            # Colección: existente o nueva
            id_coleccion = self._map_coleccion.get(coleccion_txt)
            if not id_coleccion and coleccion_txt:
                cur.execute(
                    "INSERT INTO colecciones (nombre, temporada, anio, estado, id_disenador) VALUES (%s, %s, %s, 'Activa', %s)",
                    (coleccion_txt, self.cb_temporada.get().strip(), datetime.now().year, id_dis),
                )
                id_coleccion = cur.lastrowid

            # Taller: existente o nuevo
            id_taller = self._map_taller.get(taller_txt)
            if not id_taller and taller_txt:
                cur.execute(
                    "INSERT INTO talleres (codigo, nombre, estado) VALUES (%s, %s, 'Activo')",
                    (f"TAL-{tag[-6:]}", taller_txt),
                )
                id_taller = cur.lastrowid

            # Prenda
            cur.execute(
                """
                INSERT INTO prendas (codigo, nombre, categoria, linea, temporada, descripcion, precio_venta, id_disenador)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    codigo,
                    nombre,
                    self.cb_categoria.get().strip(),
                    self.cb_linea.get().strip(),
                    self.cb_temporada.get().strip(),
                    self.ent_desc.get().strip(),
                    precio,
                    id_dis,
                ),
            )
            id_prenda = cur.lastrowid

            # Materiales (Prenda-Material)
            for mid, m_lbl, cant in self.materiales_agregados:
                if not mid:
                    cur.execute(
                        "INSERT INTO materiales (codigo, nombre, unidad_medida, stock_actual) VALUES (%s, %s, 'Metros', 100)",
                        (f"MAT-{tag[-5:]}", m_lbl),
                    )
                    mid = cur.lastrowid
                cur.execute(
                    "INSERT INTO prenda_material (id_prenda, id_material, cantidad) VALUES (%s, %s, %s)",
                    (id_prenda, mid, cant),
                )

            if id_tal:
                cur.execute("INSERT IGNORE INTO prenda_talla (id_prenda, id_talla) VALUES (%s, %s)", (id_prenda, id_tal))
            if id_col:
                cur.execute("INSERT IGNORE INTO prenda_color (id_prenda, id_color) VALUES (%s, %s)", (id_prenda, id_col))

            if cod_patron:
                cur.execute(
                    "INSERT INTO patrones (codigo, id_prenda, version, descripcion, fecha_creacion) VALUES (%s, %s, '1.0', %s, %s)",
                    (cod_patron, id_prenda, f"Patrón base {nombre}", today),
                )

            if id_taller or id_coleccion:
                cur.execute(
                    """
                    INSERT INTO ordenes_produccion (numero_orden, fecha, id_coleccion, id_taller, fecha_requerida, prioridad, estado)
                    VALUES (%s, %s, %s, %s, %s, 'Media', 'Pendiente')
                    """,
                    (f"OP-PRD-{tag}", today, id_coleccion, id_taller, today),
                )
                id_ord = cur.lastrowid
                cur.execute(
                    "INSERT INTO detalle_orden (id_orden, id_prenda, talla, color, cantidad) VALUES (%s, %s, %s, %s, 1)",
                    (id_ord, id_prenda, nombre_talla, nombre_color),
                )

            conn.commit()
            self._clear_materials()
            self.ent_codigo.delete(0, tk.END)
            self.ent_nombre.delete(0, tk.END)
            self.ent_patron.delete(0, tk.END)
            self.refresh_data()
            messagebox.showinfo(
                "Producto Registrado",
                f"Producto '{nombre}' (ID {id_prenda}) creado correctamente junto con sus relaciones.",
                parent=self,
            )
        except Exception as e:
            conn.rollback()
            messagebox.showerror("Error", f"No se pudo guardar el producto: {e}", parent=self)
        finally:
            cur.close()
            if conn.is_connected():
                conn.close()

    def _select_product_image(self):
        sel = filedialog.askopenfilename(
            title="Seleccionar imagen del nuevo producto",
            filetypes=[
                ("Imágenes", "*.png *.jpg *.jpeg *.gif *.bmp *.webp"),
                ("Todos los archivos", "*.*"),
            ],
            parent=self,
        )
        if not sel:
            return
        ref_code = self.ent_codigo.get().strip() or self.ent_nombre.get().strip() or "nuevo_producto"
        saved = save_product_image(sel, prefix=ref_code)
        self._np_img_path = saved
        self.lbl_np_img_info.config(text=f"Guardada en: {saved}")
        try:
            raw = tk.PhotoImage(file=saved)
            w, h = raw.width(), raw.height()
            max_w, max_h = 320, 140
            factor = max(1, int(max(w / max_w, h / max_h)) + (1 if (w > max_w or h > max_h) else 0))
            self._np_photo = raw.subsample(factor, factor) if factor > 1 else raw
            self.lbl_np_img_preview.config(image=self._np_photo, text="")
        except Exception:
            self._np_photo = None
            self.lbl_np_img_preview.config(image="", text=f"Imagen cargada: {os.path.basename(saved)}")
