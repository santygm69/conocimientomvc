import tkinter as tk
from tkinter import ttk, messagebox


FK_CATALOGS = {
    "id_disenador": ("disenadores", "id_disenador", "CONCAT(nombres, ' ', apellidos)"),
    "id_material": ("materiales", "id_material", "CONCAT(codigo, ' - ', nombre)"),
    "id_talla": ("tallas", "id_talla", "nombre_talla"),
    "id_color": ("colores", "id_color", "nombre_color"),
    "id_taller": ("talleres", "id_taller", "CONCAT(codigo, ' - ', nombre)"),
    "id_tienda": ("tiendas", "id_tienda", "CONCAT(codigo, ' - ', nombre)"),
    "id_cliente": ("clientes", "id_cliente", "CONCAT(documento, ' - ', nombre)"),
    "ClienteID": ("clientes", "id_cliente", "CONCAT(documento, ' - ', nombre)"),
    "id_coleccion": ("colecciones", "id_coleccion", "nombre"),
    "id_prenda": ("prendas", "id_prenda", "CONCAT(codigo, ' - ', nombre)"),
    "PrendaID": ("prendas", "id_prenda", "CONCAT(codigo, ' - ', nombre)"),
    "id_orden": ("ordenes_produccion", "id_orden", "numero_orden"),
    "OrdenID": ("ordenes_produccion", "id_orden", "numero_orden"),
    "id_venta": ("ventas", "id_venta", "numero_transaccion"),
    "MaterialID": ("materiales", "id_material", "CONCAT(codigo, ' - ', nombre)"),
    "ReporteID": ("Reportes", "ReporteID", "NombreReporte"),
    "AssetID": ("Assets", "AssetID", "NombreArchivo"),
}


class BaseCrudView(tk.Frame):
    def __init__(self, parent, form_title: str, list_title: str, fields: list, dropdown_choices: dict = None):
        super().__init__(parent, bg="#F4F6F9")
        self.controller = None
        self.fields = fields
        self.dropdown_choices = dropdown_choices or {}
        self.entries = {}
        self.comboboxes = {}
        self.fk_display_to_id = {}
        self.fk_id_to_display = {}
        self.readonly_keys = set()
        self._build_ui(form_title, list_title)

    def set_controller(self, controller):
        self.controller = controller
        self.refresh_fk_options()
        self._run("load_all")

    def refresh_fk_options(self):
        db = getattr(getattr(self.controller, "model", None), "db", None)
        for db_key in self.comboboxes:
            cb = self.comboboxes[db_key]
            disp_to_id = {}
            id_to_disp = {}
            displays = []

            if db_key in self.dropdown_choices:
                for opt in self.dropdown_choices[db_key]:
                    s_opt = str(opt)
                    displays.append(s_opt)
                    disp_to_id[s_opt] = s_opt
                    id_to_disp[s_opt] = s_opt
            elif db is not None and db_key in FK_CATALOGS:
                tbl, id_col, label_expr = FK_CATALOGS[db_key]
                try:
                    rows = db.execute_query(
                        f"SELECT {id_col} AS fk_id, {label_expr} AS fk_label FROM {tbl} ORDER BY {id_col} ASC",
                        fetch=True,
                    )
                    for r in rows:
                        fk_id = str(r["fk_id"])
                        lbl = str(r.get("fk_label") or "")
                        disp = f"{fk_id} - {lbl}".strip(" -")
                        displays.append(disp)
                        disp_to_id[disp] = fk_id
                        id_to_disp[fk_id] = disp
                except Exception:
                    pass

            self.fk_display_to_id[db_key] = disp_to_id
            self.fk_id_to_display[db_key] = id_to_disp
            cb["values"] = displays

    def _run(self, method_name: str, *args, **kwargs):
        if not self.controller:
            return
        fn = getattr(self.controller, method_name, None)
        if not fn:
            return
        try:
            fn(*args, **kwargs)
        except Exception as e:
            self.show_error(str(e))

    def _build_ui(self, form_title: str, list_title: str):
        left_panel = tk.Frame(self, bg="white", bd=1, relief="solid", width=385)
        left_panel.pack(side="left", fill="y", padx=8, pady=8)
        left_panel.pack_propagate(False)

        tk.Label(left_panel, text=form_title, bg="#1B365D", fg="white", font=("Segoe UI", 10, "bold"), pady=8).pack(fill="x")

        canvas_frame = tk.Frame(left_panel, bg="white")
        canvas_frame.pack(fill="both", expand=True, padx=4, pady=4)

        canvas = tk.Canvas(canvas_frame, bg="white", highlightthickness=0)
        scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=canvas.yview)
        self.form_inner = tk.Frame(canvas, bg="white")

        self.form_inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=self.form_inner, anchor="nw", width=350)
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        for db_key, label_text, is_readonly in self.fields:
            row_f = tk.Frame(self.form_inner, bg="white")
            row_f.pack(fill="x", padx=6, pady=3)
            tk.Label(row_f, text=label_text + ":", bg="white", fg="#2D3748", font=("Segoe UI", 8, "bold"), anchor="w").pack(fill="x")

            is_dropdown = (not is_readonly) and (db_key in FK_CATALOGS or db_key in self.dropdown_choices)
            if is_dropdown:
                cb = ttk.Combobox(row_f, font=("Segoe UI", 9))
                cb.pack(fill="x", ipady=1)
                self.comboboxes[db_key] = cb
                self.entries[db_key] = cb
            else:
                entry = tk.Entry(row_f, font=("Segoe UI", 9), relief="solid", bd=1, bg="#EDF2F7" if is_readonly else "white")
                entry.pack(fill="x", ipady=2)
                if is_readonly:
                    entry.config(state="readonly")
                    self.readonly_keys.add(db_key)
                self.entries[db_key] = entry

        btn_row1 = tk.Frame(left_panel, bg="white")
        btn_row1.pack(fill="x", padx=8, pady=(4, 2))
        for text, bg, cmd in [
            ("Guardar", "#198754", lambda: self._run("save")),
            ("Actualizar", "#0D6EFD", lambda: self._run("update")),
            ("Eliminar", "#DC3545", lambda: self._run("delete")),
            ("Limpiar", "#6C757D", self.clear_form),
        ]:
            tk.Button(btn_row1, text=text, bg=bg, fg="white", font=("Segoe UI", 8, "bold"), relief="flat", padx=6, pady=5, command=cmd).pack(
                side="left", padx=2, expand=True, fill="x"
            )

        self.btn_row2 = tk.Frame(left_panel, bg="white")
        self.btn_row2.pack(fill="x", padx=8, pady=(2, 8))
        tk.Button(self.btn_row2, text="Excel", bg="#157347", fg="white", font=("Segoe UI", 8, "bold"), relief="flat", padx=6, pady=5, command=lambda: self._run("export_excel")).pack(
            side="left", padx=2, expand=True, fill="x"
        )
        tk.Button(self.btn_row2, text="PDF", bg="#B02A37", fg="white", font=("Segoe UI", 8, "bold"), relief="flat", padx=6, pady=5, command=lambda: self._run("export_pdf")).pack(
            side="left", padx=2, expand=True, fill="x"
        )

        right_panel = tk.Frame(self, bg="white", bd=1, relief="solid")
        right_panel.pack(side="right", fill="both", expand=True, padx=(0, 8), pady=8)

        tk.Label(right_panel, text=list_title, bg="#2C5282", fg="white", font=("Segoe UI", 10, "bold"), pady=8).pack(fill="x")

        search_bar = tk.Frame(right_panel, bg="#EDF2F7", pady=6, padx=8)
        search_bar.pack(fill="x")
        tk.Label(search_bar, text="Buscar:", bg="#EDF2F7", font=("Segoe UI", 9, "bold")).pack(side="left")
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(search_bar, textvariable=self.search_var, font=("Segoe UI", 9), width=35)
        search_entry.pack(side="left", padx=6, ipady=2)
        search_entry.bind("<Return>", lambda e: self._run("search"))

        tk.Button(search_bar, text="Filtrar", bg="#2B6CB0", fg="white", font=("Segoe UI", 8, "bold"), relief="flat", padx=10, pady=3, command=lambda: self._run("search")).pack(side="left", padx=2)
        tk.Button(search_bar, text="Ver Todos", bg="#4A5568", fg="white", font=("Segoe UI", 8, "bold"), relief="flat", padx=10, pady=3, command=self._reset_search).pack(side="left", padx=2)

        tree_container = tk.Frame(right_panel, bg="white")
        tree_container.pack(fill="both", expand=True, padx=6, pady=6)

        col_ids = [f[0] for f in self.fields]
        self.tree = ttk.Treeview(tree_container, columns=col_ids, show="headings", selectmode="browse")
        vsb = ttk.Scrollbar(tree_container, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(tree_container, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        for db_key, label_text, _ in self.fields:
            self.tree.heading(db_key, text=label_text)
            self.tree.column(db_key, width=max(len(label_text) * 10, 95), minwidth=75, anchor="w")

        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        tree_container.grid_rowconfigure(0, weight=1)
        tree_container.grid_columnconfigure(0, weight=1)
        self.tree.bind("<<TreeviewSelect>>", self._on_row_select)

    def _reset_search(self):
        self.search_var.set("")
        self._run("load_all")

    def _on_row_select(self, _event):
        selected = self.tree.selection()
        if not selected:
            return
        values = self.tree.item(selected[0], "values")
        for idx, (db_key, _, _) in enumerate(self.fields):
            val = "" if idx >= len(values) or values[idx] in (None, "None") else str(values[idx])
            widget = self.entries[db_key]
            if db_key in self.comboboxes:
                disp = self.fk_id_to_display.get(db_key, {}).get(val, val)
                widget.set(disp)
            elif db_key in self.readonly_keys:
                widget.config(state="normal")
                widget.delete(0, tk.END)
                widget.insert(0, val)
                widget.config(state="readonly")
            else:
                widget.delete(0, tk.END)
                widget.insert(0, val)

    def _extract_field_value(self, db_key: str) -> str:
        widget = self.entries[db_key]
        raw = widget.get().strip()
        if db_key in self.comboboxes:
            mapping = self.fk_display_to_id.get(db_key, {})
            if raw in mapping:
                return mapping[raw]
            if " - " in raw:
                prefix = raw.split(" - ", 1)[0].strip()
                if prefix.isdigit():
                    return prefix
        return raw

    def get_form_data(self) -> dict:
        return {k: self._extract_field_value(k) for k, _, _ in self.fields}

    def clear_form(self):
        for db_key, widget in self.entries.items():
            if db_key in self.comboboxes:
                widget.set("")
            elif db_key in self.readonly_keys:
                widget.config(state="normal")
                widget.delete(0, tk.END)
                widget.config(state="readonly")
            else:
                widget.delete(0, tk.END)
        for item in self.tree.selection():
            self.tree.selection_remove(item)

    def populate_table(self, rows: list):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for row in rows:
            clean_row = ["" if v is None else v for v in row]
            self.tree.insert("", tk.END, values=clean_row)

    def get_table_rows(self) -> list:
        return [list(self.tree.item(item, "values")) for item in self.tree.get_children()]

    def get_search_term(self) -> str:
        return self.search_var.get()

    def show_info(self, msg: str):
        messagebox.showinfo("Información", msg, parent=self)

    def show_error(self, msg: str):
        messagebox.showerror("Error", msg, parent=self)

    def confirm(self, msg: str) -> bool:
        return messagebox.askyesno("Confirmar", msg, parent=self)
