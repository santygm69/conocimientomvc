import os
import tkinter as tk
from tkinter import filedialog
from views.base_crud_view import BaseCrudView
from utils.storage import save_product_image

FIELDS = [
    ("id_prenda", "ID Prenda", True),
    ("codigo", "Código", False),
    ("nombre", "Nombre", False),
    ("categoria", "Categoría", False),
    ("linea", "Línea", False),
    ("temporada", "Temporada", False),
    ("descripcion", "Descripción", False),
    ("precio_venta", "Precio Venta", False),
    ("id_disenador", "ID Diseñador", False),
]


class PrendaView(BaseCrudView):
    def __init__(self, parent):
        super().__init__(parent, "GESTIÓN DE PRENDAS", "LISTA DE PRENDAS", FIELDS)
        self._photo_img = None
        self._current_image_path = ""
        self._build_image_widget_below_designer()

    def _build_image_widget_below_designer(self):
        dis_widget = self.comboboxes.get("id_disenador") or self.entries.get("id_disenador")
        parent_container = dis_widget.master.master if dis_widget else self.entries["nombre"].master.master

        img_box = tk.LabelFrame(
            parent_container,
            text="IMAGEN DEL PRODUCTO",
            bg="white",
            fg="#1B365D",
            font=("Segoe UI", 8, "bold"),
            padx=6,
            pady=4,
        )
        if dis_widget:
            img_box.pack(fill="x", padx=2, pady=(4, 4), after=dis_widget.master)
        else:
            img_box.pack(fill="x", padx=2, pady=(4, 4))

        ctrl_row = tk.Frame(img_box, bg="white")
        ctrl_row.pack(fill="x", pady=(0, 4))

        self.lbl_img_path = tk.Label(
            ctrl_row,
            text="Sin imagen seleccionada",
            bg="white",
            fg="#4A5568",
            font=("Segoe UI", 7),
            anchor="w",
        )
        self.lbl_img_path.pack(side="left", fill="x", expand=True)

        tk.Button(
            ctrl_row,
            text="Guardar Imagen",
            bg="#2C5282",
            fg="white",
            font=("Segoe UI", 7, "bold"),
            relief="flat",
            padx=6,
            pady=2,
            command=self._choose_image,
        ).pack(side="right", padx=(4, 0))

        tk.Button(
            ctrl_row,
            text="Quitar",
            bg="#E2E8F0",
            fg="#1A202C",
            font=("Segoe UI", 7, "bold"),
            relief="flat",
            padx=5,
            pady=2,
            command=self.clear_image_preview,
        ).pack(side="right")

        self.img_preview_lbl = tk.Label(
            img_box,
            text="Vista previa de la prenda",
            bg="#F7FAFC",
            fg="#718096",
            font=("Segoe UI", 8, "italic"),
            relief="solid",
            bd=1,
            width=26,
            height=7,
        )
        self.img_preview_lbl.pack(fill="x")

    def _choose_image(self):
        path = filedialog.askopenfilename(
            title="Seleccionar imagen del producto",
            filetypes=[
                ("Imágenes", "*.png *.jpg *.jpeg *.gif *.bmp *.webp"),
                ("Todos los archivos", "*.*"),
            ],
            parent=self,
        )
        if not path:
            return
        nombre_ref = self.entries.get("codigo").get().strip() if "codigo" in self.entries else "prenda"
        saved_path = save_product_image(path, prefix=f"prenda_{nombre_ref or 'item'}")
        self.set_image_preview(saved_path)

    def set_image_preview(self, image_path: str):
        self._current_image_path = image_path or ""
        if not self._current_image_path or not os.path.exists(self._current_image_path):
            self.lbl_img_path.config(text="Sin imagen seleccionada")
            self._photo_img = None
            self.img_preview_lbl.config(image="", text="Sin imagen disponible")
            return

        self.lbl_img_path.config(text=os.path.basename(self._current_image_path))
        try:
            raw = tk.PhotoImage(file=self._current_image_path)
            w, h = raw.width(), raw.height()
            max_w, max_h = 220, 120
            factor = max(1, int(max(w / max_w, h / max_h)) + (1 if (w > max_w or h > max_h) else 0))
            self._photo_img = raw.subsample(factor, factor) if factor > 1 else raw
            self.img_preview_lbl.config(image=self._photo_img, text="")
        except Exception:
            self._photo_img = None
            self.img_preview_lbl.config(image="", text=f"Archivo: {os.path.basename(self._current_image_path)}")

    def clear_image_preview(self):
        self._current_image_path = ""
        self._photo_img = None
        self.lbl_img_path.config(text="Sin imagen seleccionada")
        self.img_preview_lbl.config(image="", text="Vista previa de la prenda")

    def get_selected_image_path(self) -> str:
        return self._current_image_path

    def _on_row_select(self, event):
        super()._on_row_select(event)
        vals = self.get_form_data()
        pid = vals.get("id_prenda", "").strip()
        if pid and self.controller and hasattr(self.controller, "get_image_for_prenda"):
            self.set_image_preview(self.controller.get_image_for_prenda(pid))

    def clear_form(self):
        super().clear_form()
        self.clear_image_preview()
