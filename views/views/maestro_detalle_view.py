import tkinter as tk
from tkinter import ttk, filedialog
from views.base_view import BaseView


class MaestroDetalleView(BaseView):
    def __init__(self, parent, controller=None):
        super().__init__(parent, controller)
        self.simular_fallo_var = tk.BooleanVar(value=False)
        self._build_ui()

    def _build_ui(self):
        sub_nb = ttk.Notebook(self)
        sub_nb.pack(fill=tk.BOTH, expand=True)

        self.tab_registro = ttk.Frame(sub_nb, padding=8)
        self.tab_consulta = ttk.Frame(sub_nb, padding=8)

        sub_nb.add(self.tab_registro, text="Registrar Orden (Maestro-Detalle)")
        sub_nb.add(self.tab_consulta, text="Consulta por Fechas")

        self._build_registro_ui(self.tab_registro)
        self._build_consulta_ui(self.tab_consulta)

    def _build_registro_ui(self, parent):
        enc = ttk.LabelFrame(parent, text="Encabezado de la Orden de Servicio", padding=10)
        enc.pack(fill=tk.X, pady=(0, 8))

        ttk.Label(enc, text="Motocicleta:").grid(row=0, column=0, sticky=tk.W, padx=4, pady=4)
        self.entries["id_moto"] = ttk.Combobox(enc, width=28, state="readonly")
        self.entries["id_moto"].grid(row=0, column=1, sticky=tk.W, padx=4, pady=4)

        ttk.Label(enc, text="Mecánico:").grid(row=0, column=2, sticky=tk.W, padx=4, pady=4)
        self.entries["id_mecanico"] = ttk.Combobox(enc, width=28, state="readonly")
        self.entries["id_mecanico"].grid(row=0, column=3, sticky=tk.W, padx=4, pady=4)

        ttk.Label(enc, text="Fecha (AAAA-MM-DD):").grid(row=1, column=0, sticky=tk.W, padx=4, pady=4)
        self.entries["fecha_orden"] = ttk.Entry(enc, width=16)
        self.entries["fecha_orden"].insert(0, "2026-12-14")
        self.entries["fecha_orden"].grid(row=1, column=1, sticky=tk.W, padx=4, pady=4)

        ttk.Label(enc, text="Estado:").grid(row=1, column=2, sticky=tk.W, padx=4, pady=4)
        self.entries["estado_orden"] = ttk.Combobox(
            enc, width=18, state="readonly", values=["Abierta", "En proceso", "Cerrada"]
        )
        self.entries["estado_orden"].set("Abierta")
        self.entries["estado_orden"].grid(row=1, column=3, sticky=tk.W, padx=4, pady=4)

        linea_box = ttk.LabelFrame(parent, text="Agregar Línea de Servicio (Precio desde BD)", padding=10)
        linea_box.pack(fill=tk.X, pady=(0, 8))

        ttk.Label(linea_box, text="Servicio:").grid(row=0, column=0, sticky=tk.W, padx=4, pady=4)
        self.entries["id_tipo_servicio"] = ttk.Combobox(linea_box, width=36, state="readonly")
        self.entries["id_tipo_servicio"].grid(row=0, column=1, sticky=tk.W, padx=4, pady=4)

        ttk.Label(linea_box, text="Cantidad:").grid(row=0, column=2, sticky=tk.W, padx=4, pady=4)
        self.cantidad_entry = ttk.Entry(linea_box, width=10)
        self.cantidad_entry.insert(0, "1")
        self.cantidad_entry.grid(row=0, column=3, sticky=tk.W, padx=4, pady=4)

        ttk.Button(linea_box, text="Agregar línea", command=self._on_add_line).grid(row=0, column=4, padx=6)
        ttk.Button(linea_box, text="Quitar línea", command=self._on_remove_line).grid(row=0, column=5, padx=4)

        cols_det = ("servicio", "cantidad", "precio_unitario", "subtotal")
        self.carrito_tree = ttk.Treeview(parent, columns=cols_det, show="headings", height=8)
        self.carrito_tree.heading("servicio", text="Tipo de Servicio")
        self.carrito_tree.heading("cantidad", text="Cantidad")
        self.carrito_tree.heading("precio_unitario", text="Valor Unitario")
        self.carrito_tree.heading("subtotal", text="Subtotal")
        self.carrito_tree.column("servicio", width=280)
        self.carrito_tree.column("cantidad", width=90, anchor=tk.CENTER)
        self.carrito_tree.column("precio_unitario", width=130, anchor=tk.E)
        self.carrito_tree.column("subtotal", width=130, anchor=tk.E)
        self.carrito_tree.pack(fill=tk.BOTH, expand=True, pady=(0, 8))

        bottom = ttk.Frame(parent)
        bottom.pack(fill=tk.X)

        totales_box = ttk.Frame(bottom)
        totales_box.pack(side=tk.LEFT)

        self.lbl_subtotal = ttk.Label(totales_box, text="Subtotal: $0.00", font=("Segoe UI", 10, "bold"))
        self.lbl_subtotal.pack(anchor=tk.W)
        self.lbl_impuesto = ttk.Label(totales_box, text="Impuesto: $0.00", font=("Segoe UI", 10))
        self.lbl_impuesto.pack(anchor=tk.W)
        self.lbl_total = ttk.Label(totales_box, text="Total: $0.00", font=("Segoe UI", 11, "bold"))
        self.lbl_total.pack(anchor=tk.W)

        acciones_box = ttk.Frame(bottom)
        acciones_box.pack(side=tk.RIGHT)

        ttk.Checkbutton(
            acciones_box,
            text="Simular error al guardar (probar ROLLBACK)",
            variable=self.simular_fallo_var,
        ).pack(anchor=tk.E, pady=(0, 4))

        btns = ttk.Frame(acciones_box)
        btns.pack(anchor=tk.E)
        ttk.Button(btns, text="Guardar Orden Completa", command=self._on_save_order).pack(side=tk.LEFT, padx=4)
        ttk.Button(btns, text="Limpiar", command=self._on_clear_order).pack(side=tk.LEFT, padx=4)

    def _build_consulta_ui(self, parent):
        filtro = ttk.LabelFrame(parent, text="Filtrar Órdenes y Exportar Reportes", padding=10)
        filtro.pack(fill=tk.X, pady=(0, 8))

        ttk.Label(filtro, text="Desde (AAAA-MM-DD):").pack(side=tk.LEFT, padx=4)
        self.fecha_ini_entry = ttk.Entry(filtro, width=14)
        self.fecha_ini_entry.insert(0, "2026-01-01")
        self.fecha_ini_entry.pack(side=tk.LEFT, padx=4)

        ttk.Label(filtro, text="Hasta (AAAA-MM-DD):").pack(side=tk.LEFT, padx=4)
        self.fecha_fin_entry = ttk.Entry(filtro, width=14)
        self.fecha_fin_entry.insert(0, "2026-12-31")
        self.fecha_fin_entry.pack(side=tk.LEFT, padx=4)

        ttk.Button(filtro, text="Consultar", command=self._on_filter_dates).pack(side=tk.LEFT, padx=6)
        ttk.Button(filtro, text="Exportar PDF Orden", command=self._on_export_pdf).pack(side=tk.LEFT, padx=6)
        ttk.Button(filtro, text="Exportar Excel", command=self._on_export_excel).pack(side=tk.LEFT, padx=6)

        cols_ord = ("id_orden", "fecha_orden", "estado_orden", "id_moto", "propietario", "mecanico", "total")
        self.ordenes_tree = ttk.Treeview(parent, columns=cols_ord, show="headings", height=7)
        for col, title, w in [
            ("id_orden", "Orden #", 80),
            ("fecha_orden", "Fecha", 110),
            ("estado_orden", "Estado", 110),
            ("id_moto", "Moto", 100),
            ("propietario", "Propietario", 180),
            ("mecanico", "Mecánico", 180),
            ("total", "Total", 120),
        ]:
            self.ordenes_tree.heading(col, text=title)
            self.ordenes_tree.column(col, width=w, anchor=tk.E if col == "total" else tk.W)
        self.ordenes_tree.pack(fill=tk.BOTH, expand=True, pady=(0, 8))
        self.ordenes_tree.bind("<<TreeviewSelect>>", self._on_select_order)

        ttk.Label(parent, text="Detalle de la Orden Seleccionada:", font=("Segoe UI", 10, "bold")).pack(
            anchor=tk.W, pady=(0, 4)
        )
        cols_d = ("id_detalle", "servicio", "precio_base", "subtotal")
        self.detalle_ord_tree = ttk.Treeview(parent, columns=cols_d, show="headings", height=6)
        self.detalle_ord_tree.heading("id_detalle", text="ID Detalle")
        self.detalle_ord_tree.heading("servicio", text="Tipo de Servicio")
        self.detalle_ord_tree.heading("precio_base", text="Precio Base")
        self.detalle_ord_tree.heading("subtotal", text="Subtotal")
        self.detalle_ord_tree.column("id_detalle", width=90)
        self.detalle_ord_tree.column("servicio", width=280)
        self.detalle_ord_tree.column("precio_base", width=130, anchor=tk.E)
        self.detalle_ord_tree.column("subtotal", width=130, anchor=tk.E)
        self.detalle_ord_tree.pack(fill=tk.BOTH, expand=True)

    def limpiar_linea_entrada(self):
        self.cantidad_entry.delete(0, tk.END)
        self.cantidad_entry.insert(0, "1")

    def clear_fields(self):
        super().clear_fields()
        self.entries["fecha_orden"].insert(0, "2026-12-14")
        self.entries["estado_orden"].set("Abierta")
        self.limpiar_linea_entrada()
        self.simular_fallo_var.set(False)

    def mostrar_carrito(self, items: list[dict], totales: dict):
        for row in self.carrito_tree.get_children():
            self.carrito_tree.delete(row)
        for it in items:
            self.carrito_tree.insert(
                "",
                tk.END,
                values=(
                    it["servicio_nombre"],
                    it["cantidad"],
                    f"{it['precio_unitario']:,.2f}",
                    f"{it['subtotal']:,.2f}",
                ),
            )
        self.lbl_subtotal.config(text=f"Subtotal: ${totales['subtotal']:,.2f}")
        self.lbl_impuesto.config(text=f"Impuesto: ${totales['impuesto']:,.2f}")
        self.lbl_total.config(text=f"Total: ${totales['total']:,.2f}")

    def _on_add_line(self):
        self.controller.agregar_linea(self.cantidad_entry.get())

    def _on_remove_line(self):
        sel = self.carrito_tree.selection()
        if not sel:
            self.controller.quitar_linea_seleccionada(None)
            return
        idx = self.carrito_tree.index(sel[0])
        self.controller.quitar_linea_seleccionada(idx)

    def _on_clear_order(self):
        self.controller.limpiar_orden()

    def _on_save_order(self):
        enc = {
            "fecha_orden": self.entries["fecha_orden"].get(),
            "estado_orden": self.entries["estado_orden"].get(),
        }
        self.controller.guardar_orden(enc, simular_fallo=self.simular_fallo_var.get())

    def get_rango_fechas(self) -> tuple[str, str]:
        return self.fecha_ini_entry.get(), self.fecha_fin_entry.get()

    def _on_filter_dates(self):
        self.controller.consultar_por_fechas()

    def _get_selected_orden_id(self) -> int | None:
        sel = self.ordenes_tree.selection()
        if not sel:
            return None
        vals = self.ordenes_tree.item(sel[0], "values")
        if not vals:
            return None
        return int(vals[0])

    def _on_select_order(self, _event):
        self.controller.seleccionar_orden_consultada(self._get_selected_orden_id())

    def _on_export_pdf(self):
        self.controller.exportar_pdf_orden(self._get_selected_orden_id())

    def _on_export_excel(self):
        self.controller.exportar_excel_ordenes()

    def pedir_ruta_guardar(
        self,
        titulo: str,
        nombre_sugerido: str,
        extension: str,
        filetypes: list[tuple[str, str]],
    ) -> str:
        return filedialog.asksaveasfilename(
            parent=self,
            title=titulo,
            initialfile=nombre_sugerido,
            defaultextension=extension,
            filetypes=filetypes,
        )

    def mostrar_ordenes_consultadas(self, ordenes: list[dict]):
        for row in self.ordenes_tree.get_children():
            self.ordenes_tree.delete(row)
        for o in ordenes:
            self.ordenes_tree.insert(
                "",
                tk.END,
                values=(
                    o["id_orden"],
                    str(o["fecha_orden"]),
                    o["estado_orden"],
                    o["id_moto"],
                    o["propietario_nombre"],
                    o["mecanico_nombre"],
                    f"{float(o['total_orden']):,.2f}",
                ),
            )

    def mostrar_detalle_orden_consultada(self, detalle: list[dict]):
        for row in self.detalle_ord_tree.get_children():
            self.detalle_ord_tree.delete(row)
        for d in detalle:
            self.detalle_ord_tree.insert(
                "",
                tk.END,
                values=(
                    d["id_detalle"],
                    d["servicio_nombre"],
                    f"{float(d['precio_base']):,.2f}",
                    f"{float(d['subtotal']):,.2f}",
                ),
            )