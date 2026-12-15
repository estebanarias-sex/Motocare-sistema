from controllers.base_controller import BaseController
from utils.report_exporter import exportar_orden_pdf, exportar_ordenes_excel


class MaestroDetalleController(BaseController):
    def __init__(self, model, view=None):
        super().__init__(model, view)
        self.items_carrito: list[dict] = []
        self._servicios_map: dict[int, dict] = {}
        self._ordenes_consultadas: list[dict] = []
        self._ordenes_map: dict[int, dict] = {}

    def cargar_datos_iniciales(self):
        try:
            self.view.set_combobox_options("id_moto", self.model.listar_motos())
            self.view.set_combobox_options("id_mecanico", self.model.listar_mecanicos_activos())

            servicios = self.model.listar_tipos_servicio()
            self._servicios_map = {int(s["id_tipo_servicio"]): s for s in servicios}
            opciones_srv = [
                (int(s["id_tipo_servicio"]), f"{s['nombre']} — ${float(s['precio_base']):,.2f}")
                for s in servicios
            ]
            self.view.set_combobox_options("id_tipo_servicio", opciones_srv)
            self._refrescar_carrito()
            self.consultar_por_fechas()
        except Exception as exc:
            self.handle_error(exc, "Error al cargar módulo maestro-detalle")

    def agregar_linea(self, cantidad_str: str):
        try:
            id_srv = self.view.get_combobox_id("id_tipo_servicio")
            if id_srv is None or int(id_srv) not in self._servicios_map:
                raise ValueError("Selecciona un tipo de servicio válido.")
            servicio = self._servicios_map[int(id_srv)]
            linea = self.model.construir_linea(servicio, cantidad_str)
            self.items_carrito.append(linea)
            self._refrescar_carrito()
            self.view.limpiar_linea_entrada()
        except Exception as exc:
            self.handle_error(exc, "Validación de línea")

    def quitar_linea_seleccionada(self, indice: int | None):
        try:
            if indice is None or indice < 0 or indice >= len(self.items_carrito):
                self.view.show_warning("Atención", "Selecciona una línea del detalle para quitar.")
                return
            self.items_carrito.pop(indice)
            self._refrescar_carrito()
        except Exception as exc:
            self.handle_error(exc, "Error al quitar línea")

    def limpiar_orden(self):
        self.items_carrito.clear()
        self.view.clear_fields()
        self._refrescar_carrito()

    def _refrescar_carrito(self):
        totales = self.model.calcular_totales(self.items_carrito)
        self.view.mostrar_carrito(self.items_carrito, totales)

    def guardar_orden(self, encabezado: dict, simular_fallo: bool = False):
        try:
            id_moto = self.view.get_combobox_id("id_moto")
            id_mecanico = self.view.get_combobox_id("id_mecanico")
            id_orden = self.model.guardar_orden_atomica(
                id_moto=id_moto,
                id_mecanico=id_mecanico,
                fecha_str=encabezado.get("fecha_orden", ""),
                estado_orden=encabezado.get("estado_orden", "Abierta"),
                items=self.items_carrito,
                simular_fallo=simular_fallo,
            )
            self.view.show_info(
                "Orden registrada",
                f"Orden #{id_orden} guardada de forma atómica con {len(self.items_carrito)} línea(s).",
            )
            self.limpiar_orden()
            self.consultar_por_fechas()
        except Exception as exc:
            self.handle_error(exc, "Transacción / ROLLBACK")

    def consultar_por_fechas(self):
        try:
            f_ini, f_fin = self.view.get_rango_fechas()
            ordenes = self.model.consultar_ordenes_por_fecha(f_ini, f_fin)
            self._ordenes_consultadas = ordenes
            self._ordenes_map = {int(o["id_orden"]): o for o in ordenes}
            self.view.mostrar_ordenes_consultadas(ordenes)
            self.view.mostrar_detalle_orden_consultada([])
        except Exception as exc:
            self.handle_error(exc, "Error en consulta por fechas")

    def seleccionar_orden_consultada(self, id_orden: int | None):
        try:
            if not id_orden:
                self.view.mostrar_detalle_orden_consultada([])
                return
            detalle = self.model.obtener_detalle_orden(int(id_orden))
            self.view.mostrar_detalle_orden_consultada(detalle)
        except Exception as exc:
            self.handle_error(exc, "Error al cargar detalle de la orden")

    def exportar_pdf_orden(self, id_orden: int | None):
        try:
            if not id_orden or int(id_orden) not in self._ordenes_map:
                self.view.show_warning("Atención", "Selecciona una orden de la tabla para exportar a PDF.")
                return
            orden = self._ordenes_map[int(id_orden)]
            detalle = self.model.obtener_detalle_orden(int(id_orden))
            ruta = self.view.pedir_ruta_guardar(
                titulo="Guardar comprobante en PDF",
                nombre_sugerido=f"orden_servicio_{id_orden}.pdf",
                extension=".pdf",
                filetypes=[("Archivo PDF", "*.pdf")],
            )
            if not ruta:
                return
            guardado = exportar_orden_pdf(ruta, orden, detalle)
            self.view.show_info("PDF generado", f"Comprobante guardado en:\n{guardado}")
        except Exception as exc:
            self.handle_error(exc, "Error al exportar PDF")

    def exportar_excel_ordenes(self):
        try:
            f_ini, f_fin = self.view.get_rango_fechas()
            if not self._ordenes_consultadas:
                self.view.show_warning("Atención", "No hay órdenes en el rango consultado para exportar.")
                return
            ruta = self.view.pedir_ruta_guardar(
                titulo="Guardar reporte en Excel",
                nombre_sugerido=f"reporte_ordenes_{f_ini}_a_{f_fin}.xlsx",
                extension=".xlsx",
                filetypes=[("Libro de Excel", "*.xlsx")],
            )
            if not ruta:
                return
            guardado = exportar_ordenes_excel(ruta, self._ordenes_consultadas, f_ini, f_fin)
            self.view.show_info("Excel generado", f"Reporte guardado en:\n{guardado}")
        except Exception as exc:
            self.handle_error(exc, "Error al exportar Excel")