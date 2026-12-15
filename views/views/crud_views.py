import tkinter as tk
from tkinter import ttk
from views.base_view import BaseView
from utils.image_helper import load_photo_preview


class PropietariosView(BaseView):
    def __init__(self, parent, controller=None):
        super().__init__(parent, controller)
        self._build_ui()

    def _build_ui(self):
        form = ttk.LabelFrame(self, text="Datos del Propietario", padding=10)
        form.pack(fill=tk.X, pady=(0, 8))

        ttk.Label(form, text="ID:").grid(row=0, column=0, sticky=tk.W, padx=4, pady=4)
        self.entries["id_propietario"] = ttk.Entry(form, width=10, state="readonly")
        self.entries["id_propietario"].grid(row=0, column=1, sticky=tk.W, padx=4, pady=4)

        ttk.Label(form, text="Nombre:").grid(row=0, column=2, sticky=tk.W, padx=4, pady=4)
        self.entries["nombre"] = ttk.Entry(form, width=28)
        self.entries["nombre"].grid(row=0, column=3, sticky=tk.W, padx=4, pady=4)

        ttk.Label(form, text="Teléfono:").grid(row=1, column=0, sticky=tk.W, padx=4, pady=4)
        self.entries["telefono"] = ttk.Entry(form, width=18)
        self.entries["telefono"].grid(row=1, column=1, sticky=tk.W, padx=4, pady=4)

        ttk.Label(form, text="Correo:").grid(row=1, column=2, sticky=tk.W, padx=4, pady=4)
        self.entries["correo"] = ttk.Entry(form, width=28)
        self.entries["correo"].grid(row=1, column=3, sticky=tk.W, padx=4, pady=4)

        ttk.Label(form, text="Ciudad:").grid(row=2, column=0, sticky=tk.W, padx=4, pady=4)
        self.entries["id_ciudad"] = ttk.Combobox(form, width=22, state="readonly")
        self.entries["id_ciudad"].grid(row=2, column=1, sticky=tk.W, padx=4, pady=4)

        btns = ttk.Frame(self)
        btns.pack(fill=tk.X, pady=4)
        ttk.Button(btns, text="Guardar", command=self._on_save).pack(side=tk.LEFT, padx=3)
        ttk.Button(btns, text="Eliminar", command=self._on_delete).pack(side=tk.LEFT, padx=3)
        ttk.Button(btns, text="Limpiar", command=self.clear_fields).pack(side=tk.LEFT, padx=3)

        ttk.Label(btns, text="Buscar:").pack(side=tk.LEFT, padx=(18, 4))
        self.search_entry = ttk.Entry(btns, width=24)
        self.search_entry.pack(side=tk.LEFT, padx=2)
        ttk.Button(btns, text="Buscar", command=self._on_search).pack(side=tk.LEFT, padx=2)
        ttk.Button(btns, text="Ver todos", command=lambda: self.controller.refrescar_tabla()).pack(side=tk.LEFT, padx=2)

        self.tree = ttk.Treeview(self, height=12)
        self.tree.pack(fill=tk.BOTH, expand=True, pady=(6, 0))
        self.tree.bind("<<TreeviewSelect>>", self._on_row_select)

    def clear_fields(self):
        self.entries["id_propietario"].config(state="normal")
        super().clear_fields()
        self.entries["id_propietario"].config(state="readonly")

    def _on_row_select(self, _event):
        vals = self.get_selected_row_values()
        if not vals or len(vals) < 5:
            return
        self.entries["id_propietario"].config(state="normal")
        self.entries["id_propietario"].delete(0, tk.END)
        self.entries["id_propietario"].insert(0, vals[0])
        self.entries["id_propietario"].config(state="readonly")

        for key, idx in [("nombre", 1), ("telefono", 2), ("correo", 3)]:
            w = self.entries[key]
            w.delete(0, tk.END)
            w.insert(0, vals[idx])
        self.set_combobox_by_id("id_ciudad", vals[4])

    def _on_save(self):
        data = {
            "id_propietario": self.entries["id_propietario"].get(),
            "nombre": self.entries["nombre"].get(),
            "telefono": self.entries["telefono"].get(),
            "correo": self.entries["correo"].get(),
        }
        self.controller.guardar(data)

    def _on_delete(self):
        self.controller.eliminar(self.entries["id_propietario"].get())

    def _on_search(self):
        self.controller.buscar(self.search_entry.get())


class MotocicletasView(BaseView):
    def __init__(self, parent, controller=None):
        super().__init__(parent, controller)
        self._photo_ref = None
        self._es_edicion = False
        self._build_ui()

    def _build_ui(self):
        top = ttk.Frame(self)
        top.pack(fill=tk.X, pady=(0, 8))

        form = ttk.LabelFrame(top, text="Datos de la Motocicleta", padding=10)
        form.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        ttk.Label(form, text="ID Moto:").grid(row=0, column=0, sticky=tk.W, padx=3, pady=3)
        self.entries["id_moto"] = ttk.Entry(form, width=14)
        self.entries["id_moto"].grid(row=0, column=1, sticky=tk.W, padx=3, pady=3)

        ttk.Label(form, text="Marca:").grid(row=0, column=2, sticky=tk.W, padx=3, pady=3)
        self.entries["marca"] = ttk.Entry(form, width=16)
        self.entries["marca"].grid(row=0, column=3, sticky=tk.W, padx=3, pady=3)

        ttk.Label(form, text="Modelo:").grid(row=0, column=4, sticky=tk.W, padx=3, pady=3)
        self.entries["modelo"] = ttk.Entry(form, width=16)
        self.entries["modelo"].grid(row=0, column=5, sticky=tk.W, padx=3, pady=3)

        ttk.Label(form, text="Cilindraje:").grid(row=1, column=0, sticky=tk.W, padx=3, pady=3)
        self.entries["cilindraje"] = ttk.Entry(form, width=14)
        self.entries["cilindraje"].grid(row=1, column=1, sticky=tk.W, padx=3, pady=3)

        ttk.Label(form, text="Año:").grid(row=1, column=2, sticky=tk.W, padx=3, pady=3)
        self.entries["anio"] = ttk.Entry(form, width=16)
        self.entries["anio"].grid(row=1, column=3, sticky=tk.W, padx=3, pady=3)

        ttk.Label(form, text="Estado:").grid(row=1, column=4, sticky=tk.W, padx=3, pady=3)
        self.entries["estado"] = ttk.Combobox(form, width=15, state="readonly", values=["Activa", "En mantenimiento", "Inactiva"])
        self.entries["estado"].set("Activa")
        self.entries["estado"].grid(row=1, column=5, sticky=tk.W, padx=3, pady=3)

        ttk.Label(form, text="Meses Gar.:").grid(row=2, column=0, sticky=tk.W, padx=3, pady=3)
        self.entries["garantia_meses"] = ttk.Entry(form, width=14)
        self.entries["garantia_meses"].insert(0, "12")
        self.entries["garantia_meses"].grid(row=2, column=1, sticky=tk.W, padx=3, pady=3)

        ttk.Label(form, text="Fecha (AAAA-MM-DD):").grid(row=2, column=2, sticky=tk.W, padx=3, pady=3)
        self.entries["fecha_registro"] = ttk.Entry(form, width=16)
        self.entries["fecha_registro"].insert(0, "2026-12-09")
        self.entries["fecha_registro"].grid(row=2, column=3, sticky=tk.W, padx=3, pady=3)

        self.garantia_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(form, text="Garantía vigente", variable=self.garantia_var).grid(row=2, column=4, columnspan=2, sticky=tk.W, padx=3)

        ttk.Label(form, text="Propietario:").grid(row=3, column=0, sticky=tk.W, padx=3, pady=3)
        self.entries["id_propietario"] = ttk.Combobox(form, width=30, state="readonly")
        self.entries["id_propietario"].grid(row=3, column=1, columnspan=3, sticky=tk.W, padx=3, pady=3)

        ttk.Label(form, text="Ruta Img:").grid(row=4, column=0, sticky=tk.W, padx=3, pady=3)
        self.entries["ruta_imagen"] = ttk.Entry(form, width=34)
        self.entries["ruta_imagen"].grid(row=4, column=1, columnspan=3, sticky=tk.W, padx=3, pady=3)
        ttk.Button(form, text="Elegir Imagen...", command=self.controller.seleccionar_imagen).grid(row=4, column=4, columnspan=2, sticky=tk.W, padx=3)

        img_box = ttk.LabelFrame(top, text="Vista Previa", padding=8)
        img_box.pack(side=tk.RIGHT, padx=(8, 0))
        self.img_label = ttk.Label(img_box, text="Sin imagen", width=22, anchor=tk.CENTER)
        self.img_label.pack()

        btns = ttk.Frame(self)
        btns.pack(fill=tk.X, pady=4)
        ttk.Button(btns, text="Guardar", command=self._on_save).pack(side=tk.LEFT, padx=3)
        ttk.Button(btns, text="Eliminar", command=self._on_delete).pack(side=tk.LEFT, padx=3)
        ttk.Button(btns, text="Limpiar", command=self.clear_fields).pack(side=tk.LEFT, padx=3)

        ttk.Label(btns, text="Buscar:").pack(side=tk.LEFT, padx=(18, 4))
        self.search_entry = ttk.Entry(btns, width=24)
        self.search_entry.pack(side=tk.LEFT, padx=2)
        ttk.Button(btns, text="Buscar", command=self._on_search).pack(side=tk.LEFT, padx=2)
        ttk.Button(btns, text="Ver todos", command=lambda: self.controller.refrescar_tabla()).pack(side=tk.LEFT, padx=2)

        self.tree = ttk.Treeview(self, height=11)
        self.tree.pack(fill=tk.BOTH, expand=True, pady=(6, 0))
        self.tree.bind("<<TreeviewSelect>>", self._on_row_select)

    def set_image_path(self, rel_path: str):
        self.entries["ruta_imagen"].delete(0, tk.END)
        self.entries["ruta_imagen"].insert(0, rel_path)
        self._update_preview(rel_path)

    def _update_preview(self, rel_path: str):
        photo, msg = load_photo_preview(rel_path)
        if photo:
            self._photo_ref = photo
            self.img_label.config(image=photo, text="")
        else:
            self._photo_ref = None
            self.img_label.config(image="", text=msg or "Sin imagen")

    def clear_fields(self):
        self._es_edicion = False
        self.entries["id_moto"].config(state="normal")
        super().clear_fields()
        self.entries["estado"].set("Activa")
        self.entries["garantia_meses"].insert(0, "12")
        self.entries["fecha_registro"].insert(0, "2026-12-09")
        self.garantia_var.set(True)
        self._update_preview("")

    def _on_row_select(self, _event):
        vals = self.get_selected_row_values()
        if not vals or len(vals) < 11:
            return
        self._es_edicion = True
        self.entries["id_moto"].config(state="normal")
        self.entries["id_moto"].delete(0, tk.END)
        self.entries["id_moto"].insert(0, vals[0])
        self.entries["id_moto"].config(state="readonly")

        for key, idx in [("marca", 1), ("modelo", 2), ("cilindraje", 3), ("anio", 4), ("garantia_meses", 7), ("ruta_imagen", 8), ("fecha_registro", 9)]:
            w = self.entries[key]
            w.delete(0, tk.END)
            w.insert(0, vals[idx])

        self.entries["estado"].set(vals[5])
        self.garantia_var.set(str(vals[6]).lower() in {"sí", "si", "true", "1"})
        self.set_combobox_by_id("id_propietario", vals[10])
        self._update_preview(str(vals[8]))

    def _on_save(self):
        data = {
            "id_moto": self.entries["id_moto"].get(),
            "marca": self.entries["marca"].get(),
            "modelo": self.entries["modelo"].get(),
            "cilindraje": self.entries["cilindraje"].get(),
            "anio": self.entries["anio"].get(),
            "estado": self.entries["estado"].get(),
            "garantia_vigente": self.garantia_var.get(),
            "garantia_meses": self.entries["garantia_meses"].get(),
            "ruta_imagen": self.entries["ruta_imagen"].get(),
            "fecha_registro": self.entries["fecha_registro"].get(),
        }
        self.controller.guardar(data, self._es_edicion)

    def _on_delete(self):
        self.controller.eliminar(self.entries["id_moto"].get())

    def _on_search(self):
        self.controller.buscar(self.search_entry.get())


class OrdenesServicioView(BaseView):
    def __init__(self, parent, controller=None):
        super().__init__(parent, controller)
        self._build_ui()

    def _build_ui(self):
        form = ttk.LabelFrame(self, text="Orden de Servicio", padding=10)
        form.pack(fill=tk.X, pady=(0, 8))

        ttk.Label(form, text="ID Orden:").grid(row=0, column=0, sticky=tk.W, padx=4, pady=4)
        self.entries["id_orden"] = ttk.Entry(form, width=10, state="readonly")
        self.entries["id_orden"].grid(row=0, column=1, sticky=tk.W, padx=4, pady=4)

        ttk.Label(form, text="Motocicleta:").grid(row=0, column=2, sticky=tk.W, padx=4, pady=4)
        self.entries["id_moto"] = ttk.Combobox(form, width=28, state="readonly")
        self.entries["id_moto"].grid(row=0, column=3, sticky=tk.W, padx=4, pady=4)

        ttk.Label(form, text="Mecánico:").grid(row=1, column=0, sticky=tk.W, padx=4, pady=4)
        self.entries["id_mecanico"] = ttk.Combobox(form, width=30, state="readonly")
        self.entries["id_mecanico"].grid(row=1, column=1, columnspan=2, sticky=tk.W, padx=4, pady=4)

        ttk.Label(form, text="Fecha (AAAA-MM-DD):").grid(row=1, column=3, sticky=tk.W, padx=4, pady=4)
        self.entries["fecha_orden"] = ttk.Entry(form, width=14)
        self.entries["fecha_orden"].insert(0, "2026-12-09")
        self.entries["fecha_orden"].grid(row=1, column=4, sticky=tk.W, padx=4, pady=4)

        ttk.Label(form, text="Estado:").grid(row=0, column=4, sticky=tk.W, padx=4, pady=4)
        self.entries["estado_orden"] = ttk.Combobox(form, width=14, state="readonly", values=["Abierta", "En proceso", "Cerrada"])
        self.entries["estado_orden"].set("Cerrada")
        self.entries["estado_orden"].grid(row=0, column=5, sticky=tk.W, padx=4, pady=4)

        btns = ttk.Frame(self)
        btns.pack(fill=tk.X, pady=4)
        ttk.Button(btns, text="Guardar", command=self._on_save).pack(side=tk.LEFT, padx=3)
        ttk.Button(btns, text="Eliminar", command=self._on_delete).pack(side=tk.LEFT, padx=3)
        ttk.Button(btns, text="Limpiar", command=self.clear_fields).pack(side=tk.LEFT, padx=3)

        ttk.Label(btns, text="Buscar:").pack(side=tk.LEFT, padx=(18, 4))
        self.search_entry = ttk.Entry(btns, width=24)
        self.search_entry.pack(side=tk.LEFT, padx=2)
        ttk.Button(btns, text="Buscar", command=self._on_search).pack(side=tk.LEFT, padx=2)
        ttk.Button(btns, text="Ver todos", command=lambda: self.controller.refrescar_tabla()).pack(side=tk.LEFT, padx=2)

        self.tree = ttk.Treeview(self, height=12)
        self.tree.pack(fill=tk.BOTH, expand=True, pady=(6, 0))
        self.tree.bind("<<TreeviewSelect>>", self._on_row_select)

    def clear_fields(self):
        self.entries["id_orden"].config(state="normal")
        super().clear_fields()
        self.entries["id_orden"].config(state="readonly")
        self.entries["fecha_orden"].insert(0, "2026-12-09")
        self.entries["estado_orden"].set("Cerrada")

    def _on_row_select(self, _event):
        vals = self.get_selected_row_values()
        if not vals or len(vals) < 8:
            return
        self.entries["id_orden"].config(state="normal")
        self.entries["id_orden"].delete(0, tk.END)
        self.entries["id_orden"].insert(0, vals[0])
        self.entries["id_orden"].config(state="readonly")

        self.set_combobox_by_id("id_moto", vals[1])
        self.set_combobox_by_id("id_mecanico", vals[4])

        self.entries["fecha_orden"].delete(0, tk.END)
        self.entries["fecha_orden"].insert(0, vals[6])
        self.entries["estado_orden"].set(vals[7])

    def _on_save(self):
        data = {
            "id_orden": self.entries["id_orden"].get(),
            "fecha_orden": self.entries["fecha_orden"].get(),
            "estado_orden": self.entries["estado_orden"].get(),
        }
        self.controller.guardar(data)

    def _on_delete(self):
        self.controller.eliminar(self.entries["id_orden"].get())

    def _on_search(self):
        self.controller.buscar(self.search_entry.get())
class CiudadesView(BaseView):
    def __init__(self, parent, controller=None):
        super().__init__(parent, controller)
        self._build_ui()

    def _build_ui(self):
        form = ttk.LabelFrame(self, text="Datos de la Ciudad", padding=10)
        form.pack(fill=tk.X, pady=(0, 8))

        ttk.Label(form, text="ID:").grid(row=0, column=0, sticky=tk.W, padx=4, pady=4)
        self.entries["id_ciudad"] = ttk.Entry(form, width=10, state="readonly")
        self.entries["id_ciudad"].grid(row=0, column=1, sticky=tk.W, padx=4, pady=4)

        ttk.Label(form, text="Nombre:").grid(row=0, column=2, sticky=tk.W, padx=4, pady=4)
        self.entries["nombre"] = ttk.Entry(form, width=30)
        self.entries["nombre"].grid(row=0, column=3, sticky=tk.W, padx=4, pady=4)

        btns = ttk.Frame(self)
        btns.pack(fill=tk.X, pady=4)
        ttk.Button(btns, text="Guardar", command=self._on_save).pack(side=tk.LEFT, padx=3)
        ttk.Button(btns, text="Eliminar", command=self._on_delete).pack(side=tk.LEFT, padx=3)
        ttk.Button(btns, text="Limpiar", command=self.clear_fields).pack(side=tk.LEFT, padx=3)

        ttk.Label(btns, text="Buscar:").pack(side=tk.LEFT, padx=(18, 4))
        self.search_entry = ttk.Entry(btns, width=24)
        self.search_entry.pack(side=tk.LEFT, padx=2)
        ttk.Button(btns, text="Buscar", command=self._on_search).pack(side=tk.LEFT, padx=2)
        ttk.Button(btns, text="Ver todos", command=lambda: self.controller.refrescar_tabla()).pack(side=tk.LEFT, padx=2)

        self.tree = ttk.Treeview(self, height=12)
        self.tree.pack(fill=tk.BOTH, expand=True, pady=(6, 0))
        self.tree.bind("<<TreeviewSelect>>", self._on_row_select)

    def clear_fields(self):
        self.entries["id_ciudad"].config(state="normal")
        super().clear_fields()
        self.entries["id_ciudad"].config(state="readonly")

    def _on_row_select(self, _event):
        vals = self.get_selected_row_values()
        if not vals or len(vals) < 2:
            return
        self.entries["id_ciudad"].config(state="normal")
        self.entries["id_ciudad"].delete(0, tk.END)
        self.entries["id_ciudad"].insert(0, vals[0])
        self.entries["id_ciudad"].config(state="readonly")

        self.entries["nombre"].delete(0, tk.END)
        self.entries["nombre"].insert(0, vals[1])

    def _on_save(self):
        data = {
            "id_ciudad": self.entries["id_ciudad"].get(),
            "nombre": self.entries["nombre"].get(),
        }
        self.controller.guardar(data)

    def _on_delete(self):
        self.controller.eliminar(self.entries["id_ciudad"].get())

    def _on_search(self):
        self.controller.buscar(self.search_entry.get())


class MecanicosView(BaseView):
    def __init__(self, parent, controller=None):
        super().__init__(parent, controller)
        self.activo_var = tk.BooleanVar(value=True)
        self._build_ui()

    def _build_ui(self):
        form = ttk.LabelFrame(self, text="Datos del Mecánico", padding=10)
        form.pack(fill=tk.X, pady=(0, 8))

        ttk.Label(form, text="ID:").grid(row=0, column=0, sticky=tk.W, padx=4, pady=4)
        self.entries["id_mecanico"] = ttk.Entry(form, width=10, state="readonly")
        self.entries["id_mecanico"].grid(row=0, column=1, sticky=tk.W, padx=4, pady=4)

        ttk.Label(form, text="Nombre:").grid(row=0, column=2, sticky=tk.W, padx=4, pady=4)
        self.entries["nombre"] = ttk.Entry(form, width=28)
        self.entries["nombre"].grid(row=0, column=3, sticky=tk.W, padx=4, pady=4)

        ttk.Label(form, text="Especialidad:").grid(row=1, column=0, sticky=tk.W, padx=4, pady=4)
        self.entries["especialidad"] = ttk.Entry(form, width=28)
        self.entries["especialidad"].grid(row=1, column=1, columnspan=2, sticky=tk.W, padx=4, pady=4)

        ttk.Checkbutton(form, text="Activo", variable=self.activo_var).grid(row=1, column=3, sticky=tk.W, padx=4, pady=4)

        btns = ttk.Frame(self)
        btns.pack(fill=tk.X, pady=4)
        ttk.Button(btns, text="Guardar", command=self._on_save).pack(side=tk.LEFT, padx=3)
        ttk.Button(btns, text="Eliminar", command=self._on_delete).pack(side=tk.LEFT, padx=3)
        ttk.Button(btns, text="Limpiar", command=self.clear_fields).pack(side=tk.LEFT, padx=3)

        ttk.Label(btns, text="Buscar:").pack(side=tk.LEFT, padx=(18, 4))
        self.search_entry = ttk.Entry(btns, width=24)
        self.search_entry.pack(side=tk.LEFT, padx=2)
        ttk.Button(btns, text="Buscar", command=self._on_search).pack(side=tk.LEFT, padx=2)
        ttk.Button(btns, text="Ver todos", command=lambda: self.controller.refrescar_tabla()).pack(side=tk.LEFT, padx=2)

        self.tree = ttk.Treeview(self, height=12)
        self.tree.pack(fill=tk.BOTH, expand=True, pady=(6, 0))
        self.tree.bind("<<TreeviewSelect>>", self._on_row_select)

    def clear_fields(self):
        self.entries["id_mecanico"].config(state="normal")
        super().clear_fields()
        self.entries["id_mecanico"].config(state="readonly")
        self.activo_var.set(True)

    def _on_row_select(self, _event):
        vals = self.get_selected_row_values()
        if not vals or len(vals) < 4:
            return
        self.entries["id_mecanico"].config(state="normal")
        self.entries["id_mecanico"].delete(0, tk.END)
        self.entries["id_mecanico"].insert(0, vals[0])
        self.entries["id_mecanico"].config(state="readonly")

        self.entries["nombre"].delete(0, tk.END)
        self.entries["nombre"].insert(0, vals[1])

        self.entries["especialidad"].delete(0, tk.END)
        self.entries["especialidad"].insert(0, vals[2])

        self.activo_var.set(str(vals[3]).lower() in {"sí", "si", "true", "1"})

    def _on_save(self):
        data = {
            "id_mecanico": self.entries["id_mecanico"].get(),
            "nombre": self.entries["nombre"].get(),
            "especialidad": self.entries["especialidad"].get(),
            "activo": self.activo_var.get(),
        }
        self.controller.guardar(data)

    def _on_delete(self):
        self.controller.eliminar(self.entries["id_mecanico"].get())

    def _on_search(self):
        self.controller.buscar(self.search_entry.get())


class TiposServicioView(BaseView):
    def __init__(self, parent, controller=None):
        super().__init__(parent, controller)
        self._build_ui()

    def _build_ui(self):
        form = ttk.LabelFrame(self, text="Datos del Tipo de Servicio", padding=10)
        form.pack(fill=tk.X, pady=(0, 8))

        ttk.Label(form, text="ID:").grid(row=0, column=0, sticky=tk.W, padx=4, pady=4)
        self.entries["id_tipo_servicio"] = ttk.Entry(form, width=10, state="readonly")
        self.entries["id_tipo_servicio"].grid(row=0, column=1, sticky=tk.W, padx=4, pady=4)

        ttk.Label(form, text="Nombre:").grid(row=0, column=2, sticky=tk.W, padx=4, pady=4)
        self.entries["nombre"] = ttk.Entry(form, width=28)
        self.entries["nombre"].grid(row=0, column=3, sticky=tk.W, padx=4, pady=4)

        ttk.Label(form, text="Precio Base:").grid(row=1, column=0, sticky=tk.W, padx=4, pady=4)
        self.entries["precio_base"] = ttk.Entry(form, width=18)
        self.entries["precio_base"].grid(row=1, column=1, sticky=tk.W, padx=4, pady=4)

        btns = ttk.Frame(self)
        btns.pack(fill=tk.X, pady=4)
        ttk.Button(btns, text="Guardar", command=self._on_save).pack(side=tk.LEFT, padx=3)
        ttk.Button(btns, text="Eliminar", command=self._on_delete).pack(side=tk.LEFT, padx=3)
        ttk.Button(btns, text="Limpiar", command=self.clear_fields).pack(side=tk.LEFT, padx=3)

        ttk.Label(btns, text="Buscar:").pack(side=tk.LEFT, padx=(18, 4))
        self.search_entry = ttk.Entry(btns, width=24)
        self.search_entry.pack(side=tk.LEFT, padx=2)
        ttk.Button(btns, text="Buscar", command=self._on_search).pack(side=tk.LEFT, padx=2)
        ttk.Button(btns, text="Ver todos", command=lambda: self.controller.refrescar_tabla()).pack(side=tk.LEFT, padx=2)

        self.tree = ttk.Treeview(self, height=12)
        self.tree.pack(fill=tk.BOTH, expand=True, pady=(6, 0))
        self.tree.bind("<<TreeviewSelect>>", self._on_row_select)

    def clear_fields(self):
        self.entries["id_tipo_servicio"].config(state="normal")
        super().clear_fields()
        self.entries["id_tipo_servicio"].config(state="readonly")

    def _on_row_select(self, _event):
        vals = self.get_selected_row_values()
        if not vals or len(vals) < 3:
            return
        self.entries["id_tipo_servicio"].config(state="normal")
        self.entries["id_tipo_servicio"].delete(0, tk.END)
        self.entries["id_tipo_servicio"].insert(0, vals[0])
        self.entries["id_tipo_servicio"].config(state="readonly")

        self.entries["nombre"].delete(0, tk.END)
        self.entries["nombre"].insert(0, vals[1])

        self.entries["precio_base"].delete(0, tk.END)
        self.entries["precio_base"].insert(0, vals[2])

    def _on_save(self):
        data = {
            "id_tipo_servicio": self.entries["id_tipo_servicio"].get(),
            "nombre": self.entries["nombre"].get(),
            "precio_base": self.entries["precio_base"].get(),
        }
        self.controller.guardar(data)

    def _on_delete(self):
        self.controller.eliminar(self.entries["id_tipo_servicio"].get())

    def _on_search(self):
        self.controller.buscar(self.search_entry.get())


class DetalleMantenimientoView(BaseView):
    def __init__(self, parent, controller=None):
        super().__init__(parent, controller)
        self._build_ui()

    def _build_ui(self):
        form = ttk.LabelFrame(self, text="Detalle de Mantenimiento", padding=10)
        form.pack(fill=tk.X, pady=(0, 8))

        ttk.Label(form, text="ID Detalle:").grid(row=0, column=0, sticky=tk.W, padx=4, pady=4)
        self.entries["id_detalle"] = ttk.Entry(form, width=10, state="readonly")
        self.entries["id_detalle"].grid(row=0, column=1, sticky=tk.W, padx=4, pady=4)

        ttk.Label(form, text="Orden:").grid(row=0, column=2, sticky=tk.W, padx=4, pady=4)
        self.entries["id_orden"] = ttk.Combobox(form, width=26, state="readonly")
        self.entries["id_orden"].grid(row=0, column=3, sticky=tk.W, padx=4, pady=4)

        ttk.Label(form, text="Tipo Servicio:").grid(row=1, column=0, sticky=tk.W, padx=4, pady=4)
        self.entries["id_tipo_servicio"] = ttk.Combobox(form, width=28, state="readonly")
        self.entries["id_tipo_servicio"].grid(row=1, column=1, columnspan=2, sticky=tk.W, padx=4, pady=4)

        ttk.Label(form, text="Costo:").grid(row=1, column=3, sticky=tk.W, padx=4, pady=4)
        self.entries["costo"] = ttk.Entry(form, width=16)
        self.entries["costo"].grid(row=1, column=4, sticky=tk.W, padx=4, pady=4)

        btns = ttk.Frame(self)
        btns.pack(fill=tk.X, pady=4)
        ttk.Button(btns, text="Guardar", command=self._on_save).pack(side=tk.LEFT, padx=3)
        ttk.Button(btns, text="Eliminar", command=self._on_delete).pack(side=tk.LEFT, padx=3)
        ttk.Button(btns, text="Limpiar", command=self.clear_fields).pack(side=tk.LEFT, padx=3)

        ttk.Label(btns, text="Buscar:").pack(side=tk.LEFT, padx=(18, 4))
        self.search_entry = ttk.Entry(btns, width=24)
        self.search_entry.pack(side=tk.LEFT, padx=2)
        ttk.Button(btns, text="Buscar", command=self._on_search).pack(side=tk.LEFT, padx=2)
        ttk.Button(btns, text="Ver todos", command=lambda: self.controller.refrescar_tabla()).pack(side=tk.LEFT, padx=2)

        self.tree = ttk.Treeview(self, height=12)
        self.tree.pack(fill=tk.BOTH, expand=True, pady=(6, 0))
        self.tree.bind("<<TreeviewSelect>>", self._on_row_select)

    def clear_fields(self):
        self.entries["id_detalle"].config(state="normal")
        super().clear_fields()
        self.entries["id_detalle"].config(state="readonly")

    def _on_row_select(self, _event):
        vals = self.get_selected_row_values()
        if not vals or len(vals) < 6:
            return
        self.entries["id_detalle"].config(state="normal")
        self.entries["id_detalle"].delete(0, tk.END)
        self.entries["id_detalle"].insert(0, vals[0])
        self.entries["id_detalle"].config(state="readonly")

        self.set_combobox_by_id("id_orden", vals[1])
        self.set_combobox_by_id("id_tipo_servicio", vals[3])

        self.entries["costo"].delete(0, tk.END)
        self.entries["costo"].insert(0, vals[5])

    def _on_save(self):
        data = {
            "id_detalle": self.entries["id_detalle"].get(),
            "costo": self.entries["costo"].get(),
        }
        self.controller.guardar(data)

    def _on_delete(self):
        self.controller.eliminar(self.entries["id_detalle"].get())

    def _on_search(self):
        self.controller.buscar(self.search_entry.get())