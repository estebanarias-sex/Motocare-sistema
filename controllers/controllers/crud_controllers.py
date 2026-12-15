from controllers.base_controller import BaseController
from utils.image_helper import save_image_to_project


class PropietarioController(BaseController):
    def __init__(self, model, view=None):
        super().__init__(model, view)

    def cargar_datos_iniciales(self):
        try:
            self.view.set_combobox_options("id_ciudad", self.model.listar_ciudades())
            self.refrescar_tabla()
        except Exception as exc:
            self.handle_error(exc, "Error al cargar propietarios")

    def refrescar_tabla(self):
        try:
            rows = self.model.listar()
            self._mostrar_filas(rows)
        except Exception as exc:
            self.handle_error(exc, "Error al listar propietarios")

    def buscar(self, texto: str):
        try:
            rows = self.model.buscar(texto) if texto.strip() else self.model.listar()
            self._mostrar_filas(rows)
        except Exception as exc:
            self.handle_error(exc, "Error en búsqueda")

    def _mostrar_filas(self, rows: list[dict]):
        cols = ["id_propietario", "nombre", "telefono", "correo", "id_ciudad", "ciudad_nombre"]
        headings = {
            "id_propietario": "ID",
            "nombre": "Nombre",
            "telefono": "Teléfono",
            "correo": "Correo",
            "id_ciudad": "ID Ciudad",
            "ciudad_nombre": "Ciudad",
        }
        tuples = [
            (r["id_propietario"], r["nombre"], r["telefono"], r["correo"], r["id_ciudad"], r["ciudad_nombre"])
            for r in rows
        ]
        self.view.populate_treeview(cols, headings, tuples)

    def guardar(self, data: dict):
        try:
            id_prop = data.get("id_propietario", "").strip()
            id_ciudad = self.view.get_combobox_id("id_ciudad")
            if id_prop:
                self.model.actualizar(int(id_prop), data["nombre"], data["telefono"], data["correo"], id_ciudad)
                self.view.show_info("Éxito", "Propietario actualizado correctamente.")
            else:
                self.model.crear(data["nombre"], data["telefono"], data["correo"], id_ciudad)
                self.view.show_info("Éxito", "Propietario registrado correctamente.")
            self.view.clear_fields()
            self.refrescar_tabla()
        except Exception as exc:
            self.handle_error(exc, "Validación / Base de datos")

    def eliminar(self, id_prop_str: str):
        try:
            if not id_prop_str.strip():
                self.view.show_warning("Atención", "Selecciona un propietario de la tabla.")
                return
            if not self.view.confirm_delete("¿Deseas eliminar este propietario?"):
                return
            self.model.eliminar(int(id_prop_str))
            self.view.show_info("Éxito", "Propietario eliminado.")
            self.view.clear_fields()
            self.refrescar_tabla()
        except Exception as exc:
            self.handle_error(exc, "Error al eliminar")


class MotocicletaController(BaseController):
    def __init__(self, model, view=None):
        super().__init__(model, view)

    def cargar_datos_iniciales(self):
        try:
            self.view.set_combobox_options("id_propietario", self.model.listar_propietarios())
            self.refrescar_tabla()
        except Exception as exc:
            self.handle_error(exc, "Error al cargar motocicletas")

    def refrescar_tabla(self):
        try:
            rows = self.model.listar()
            self._mostrar_filas(rows)
        except Exception as exc:
            self.handle_error(exc, "Error al listar motocicletas")

    def buscar(self, texto: str):
        try:
            rows = self.model.buscar(texto) if texto.strip() else self.model.listar()
            self._mostrar_filas(rows)
        except Exception as exc:
            self.handle_error(exc, "Error en búsqueda")

    def _mostrar_filas(self, rows: list[dict]):
        cols = [
            "id_moto",
            "marca",
            "modelo",
            "cilindraje",
            "anio",
            "estado",
            "garantia_vigente",
            "garantia_meses",
            "ruta_imagen",
            "fecha_registro",
            "id_propietario",
            "propietario_nombre",
        ]
        headings = {
            "id_moto": "ID Moto",
            "marca": "Marca",
            "modelo": "Modelo",
            "cilindraje": "CC",
            "anio": "Año",
            "estado": "Estado",
            "garantia_vigente": "Garantía",
            "garantia_meses": "Meses Gar.",
            "ruta_imagen": "Ruta Imagen",
            "fecha_registro": "Fecha Reg.",
            "id_propietario": "ID Prop.",
            "propietario_nombre": "Propietario",
        }
        tuples = [
            (
                r["id_moto"],
                r["marca"],
                r["modelo"],
                r["cilindraje"],
                r["anio"],
                r["estado"],
                "Sí" if r["garantia_vigente"] else "No",
                r["garantia_meses"],
                r.get("ruta_imagen") or "",
                str(r["fecha_registro"]),
                r["id_propietario"],
                r["propietario_nombre"],
            )
            for r in rows
        ]
        self.view.populate_treeview(cols, headings, tuples)

    def seleccionar_imagen(self):
        try:
            archivo = self.view.select_image_file()
            if not archivo:
                return
            ruta_relativa = save_image_to_project(archivo)
            self.view.set_image_path(ruta_relativa)
        except Exception as exc:
            self.handle_error(exc, "Error al cargar imagen")

    def guardar(self, data: dict, es_actualizacion: bool):
        try:
            id_prop = self.view.get_combobox_id("id_propietario")
            if es_actualizacion:
                self.model.actualizar(
                    data["id_moto"],
                    data["marca"],
                    data["modelo"],
                    data["cilindraje"],
                    data["anio"],
                    data["estado"],
                    data["garantia_vigente"],
                    data["garantia_meses"],
                    data["ruta_imagen"],
                    id_prop,
                )
                self.view.show_info("Éxito", "Motocicleta actualizada correctamente.")
            else:
                self.model.crear(
                    data["id_moto"],
                    data["marca"],
                    data["modelo"],
                    data["cilindraje"],
                    data["anio"],
                    data["estado"],
                    data["garantia_vigente"],
                    data["garantia_meses"],
                    data["ruta_imagen"],
                    data["fecha_registro"],
                    id_prop,
                )
                self.view.show_info("Éxito", "Motocicleta registrada correctamente.")
            self.view.clear_fields()
            self.refrescar_tabla()
        except Exception as exc:
            self.handle_error(exc, "Validación / Base de datos")

    def eliminar(self, id_moto: str):
        try:
            if not id_moto.strip():
                self.view.show_warning("Atención", "Selecciona una motocicleta de la tabla.")
                return
            if not self.view.confirm_delete(f"¿Deseas eliminar la motocicleta {id_moto}?"):
                return
            self.model.eliminar(id_moto)
            self.view.show_info("Éxito", "Motocicleta eliminada.")
            self.view.clear_fields()
            self.refrescar_tabla()
        except Exception as exc:
            self.handle_error(exc, "Error al eliminar")


class OrdenServicioController(BaseController):
    def __init__(self, model, view=None):
        super().__init__(model, view)

    def cargar_datos_iniciales(self):
        try:
            self.view.set_combobox_options("id_moto", self.model.listar_motos())
            self.view.set_combobox_options("id_mecanico", self.model.listar_mecanicos())
            self.refrescar_tabla()
        except Exception as exc:
            self.handle_error(exc, "Error al cargar órdenes")

    def refrescar_tabla(self):
        try:
            rows = self.model.listar()
            self._mostrar_filas(rows)
        except Exception as exc:
            self.handle_error(exc, "Error al listar órdenes")

    def buscar(self, texto: str):
        try:
            rows = self.model.buscar(texto) if texto.strip() else self.model.listar()
            self._mostrar_filas(rows)
        except Exception as exc:
            self.handle_error(exc, "Error en búsqueda")

    def _mostrar_filas(self, rows: list[dict]):
        cols = ["id_orden", "id_moto", "marca", "modelo", "id_mecanico", "mecanico_nombre", "fecha_orden", "estado_orden"]
        headings = {
            "id_orden": "Orden #",
            "id_moto": "Moto",
            "marca": "Marca",
            "modelo": "Modelo",
            "id_mecanico": "ID Mec.",
            "mecanico_nombre": "Mecánico",
            "fecha_orden": "Fecha",
            "estado_orden": "Estado",
        }
        tuples = [
            (
                r["id_orden"],
                r["id_moto"],
                r["marca"],
                r["modelo"],
                r["id_mecanico"],
                r["mecanico_nombre"],
                str(r["fecha_orden"]),
                r["estado_orden"],
            )
            for r in rows
        ]
        self.view.populate_treeview(cols, headings, tuples)

    def guardar(self, data: dict):
        try:
            id_moto = self.view.get_combobox_id("id_moto")
            id_mecanico = self.view.get_combobox_id("id_mecanico")
            id_orden = data.get("id_orden", "").strip()
            if id_orden:
                self.model.actualizar(id_orden, id_moto, id_mecanico, data["fecha_orden"], data["estado_orden"])
                self.view.show_info("Éxito", "Orden de servicio actualizada.")
            else:
                self.model.crear(id_moto, id_mecanico, data["fecha_orden"], data["estado_orden"])
                self.view.show_info("Éxito", "Orden de servicio creada.")
            self.view.clear_fields()
            self.refrescar_tabla()
        except Exception as exc:
            self.handle_error(exc, "Validación / Base de datos")

    def eliminar(self, id_orden_str: str):
        try:
            if not id_orden_str.strip():
                self.view.show_warning("Atención", "Selecciona una orden de la tabla.")
                return
            if not self.view.confirm_delete("¿Deseas eliminar esta orden de servicio?"):
                return
            self.model.eliminar(id_orden_str)
            self.view.show_info("Éxito", "Orden eliminada.")
            self.view.clear_fields()
            self.refrescar_tabla()
        except Exception as exc:
            self.handle_error(exc, "Error al eliminar")
class CiudadController(BaseController):
    def __init__(self, model, view=None):
        super().__init__(model, view)

    def cargar_datos_iniciales(self):
        self.refrescar_tabla()

    def refrescar_tabla(self):
        try:
            rows = self.model.listar()
            self._mostrar_filas(rows)
        except Exception as exc:
            self.handle_error(exc, "Error al listar ciudades")

    def buscar(self, texto: str):
        try:
            rows = self.model.buscar(texto) if texto.strip() else self.model.listar()
            self._mostrar_filas(rows)
        except Exception as exc:
            self.handle_error(exc, "Error en búsqueda")

    def _mostrar_filas(self, rows: list[dict]):
        cols = ["id_ciudad", "nombre"]
        headings = {"id_ciudad": "ID", "nombre": "Ciudad"}
        tuples = [(r["id_ciudad"], r["nombre"]) for r in rows]
        self.view.populate_treeview(cols, headings, tuples)

    def guardar(self, data: dict):
        try:
            id_val = data.get("id_ciudad", "").strip()
            if id_val:
                self.model.actualizar(int(id_val), data["nombre"])
                self.view.show_info("Éxito", "Ciudad actualizada correctamente.")
            else:
                self.model.crear(data["nombre"])
                self.view.show_info("Éxito", "Ciudad registrada correctamente.")
            self.view.clear_fields()
            self.refrescar_tabla()
        except Exception as exc:
            self.handle_error(exc, "Validación / Base de datos")

    def eliminar(self, id_str: str):
        try:
            if not id_str.strip():
                self.view.show_warning("Atención", "Selecciona una ciudad de la tabla.")
                return
            if not self.view.confirm_delete("¿Deseas eliminar esta ciudad?"):
                return
            self.model.eliminar(int(id_str))
            self.view.show_info("Éxito", "Ciudad eliminada.")
            self.view.clear_fields()
            self.refrescar_tabla()
        except Exception as exc:
            self.handle_error(exc, "Error al eliminar")


class MecanicoController(BaseController):
    def __init__(self, model, view=None):
        super().__init__(model, view)

    def cargar_datos_iniciales(self):
        self.refrescar_tabla()

    def refrescar_tabla(self):
        try:
            rows = self.model.listar()
            self._mostrar_filas(rows)
        except Exception as exc:
            self.handle_error(exc, "Error al listar mecánicos")

    def buscar(self, texto: str):
        try:
            rows = self.model.buscar(texto) if texto.strip() else self.model.listar()
            self._mostrar_filas(rows)
        except Exception as exc:
            self.handle_error(exc, "Error en búsqueda")

    def _mostrar_filas(self, rows: list[dict]):
        cols = ["id_mecanico", "nombre", "especialidad", "activo"]
        headings = {
            "id_mecanico": "ID",
            "nombre": "Nombre",
            "especialidad": "Especialidad",
            "activo": "Activo",
        }
        tuples = [
            (r["id_mecanico"], r["nombre"], r["especialidad"], "Sí" if r["activo"] else "No")
            for r in rows
        ]
        self.view.populate_treeview(cols, headings, tuples)

    def guardar(self, data: dict):
        try:
            id_val = data.get("id_mecanico", "").strip()
            if id_val:
                self.model.actualizar(int(id_val), data["nombre"], data["especialidad"], data["activo"])
                self.view.show_info("Éxito", "Mecánico actualizado correctamente.")
            else:
                self.model.crear(data["nombre"], data["especialidad"], data["activo"])
                self.view.show_info("Éxito", "Mecánico registrado correctamente.")
            self.view.clear_fields()
            self.refrescar_tabla()
        except Exception as exc:
            self.handle_error(exc, "Validación / Base de datos")

    def eliminar(self, id_str: str):
        try:
            if not id_str.strip():
                self.view.show_warning("Atención", "Selecciona un mecánico de la tabla.")
                return
            if not self.view.confirm_delete("¿Deseas eliminar este mecánico?"):
                return
            self.model.eliminar(int(id_str))
            self.view.show_info("Éxito", "Mecánico eliminado.")
            self.view.clear_fields()
            self.refrescar_tabla()
        except Exception as exc:
            self.handle_error(exc, "Error al eliminar")


class TipoServicioController(BaseController):
    def __init__(self, model, view=None):
        super().__init__(model, view)

    def cargar_datos_iniciales(self):
        self.refrescar_tabla()

    def refrescar_tabla(self):
        try:
            rows = self.model.listar()
            self._mostrar_filas(rows)
        except Exception as exc:
            self.handle_error(exc, "Error al listar tipos de servicio")

    def buscar(self, texto: str):
        try:
            rows = self.model.buscar(texto) if texto.strip() else self.model.listar()
            self._mostrar_filas(rows)
        except Exception as exc:
            self.handle_error(exc, "Error en búsqueda")

    def _mostrar_filas(self, rows: list[dict]):
        cols = ["id_tipo_servicio", "nombre", "precio_base"]
        headings = {
            "id_tipo_servicio": "ID",
            "nombre": "Tipo de Servicio",
            "precio_base": "Precio Base",
        }
        tuples = [(r["id_tipo_servicio"], r["nombre"], r["precio_base"]) for r in rows]
        self.view.populate_treeview(cols, headings, tuples)

    def guardar(self, data: dict):
        try:
            id_val = data.get("id_tipo_servicio", "").strip()
            if id_val:
                self.model.actualizar(int(id_val), data["nombre"], data["precio_base"])
                self.view.show_info("Éxito", "Tipo de servicio actualizado correctamente.")
            else:
                self.model.crear(data["nombre"], data["precio_base"])
                self.view.show_info("Éxito", "Tipo de servicio registrado correctamente.")
            self.view.clear_fields()
            self.refrescar_tabla()
        except Exception as exc:
            self.handle_error(exc, "Validación / Base de datos")

    def eliminar(self, id_str: str):
        try:
            if not id_str.strip():
                self.view.show_warning("Atención", "Selecciona un tipo de servicio de la tabla.")
                return
            if not self.view.confirm_delete("¿Deseas eliminar este tipo de servicio?"):
                return
            self.model.eliminar(int(id_str))
            self.view.show_info("Éxito", "Tipo de servicio eliminado.")
            self.view.clear_fields()
            self.refrescar_tabla()
        except Exception as exc:
            self.handle_error(exc, "Error al eliminar")


class DetalleMantenimientoController(BaseController):
    def __init__(self, model, view=None):
        super().__init__(model, view)

    def cargar_datos_iniciales(self):
        try:
            self.view.set_combobox_options("id_orden", self.model.listar_ordenes())
            self.view.set_combobox_options("id_tipo_servicio", self.model.listar_tipos_servicio())
            self.refrescar_tabla()
        except Exception as exc:
            self.handle_error(exc, "Error al cargar detalles")

    def refrescar_tabla(self):
        try:
            rows = self.model.listar()
            self._mostrar_filas(rows)
        except Exception as exc:
            self.handle_error(exc, "Error al listar detalles")

    def buscar(self, texto: str):
        try:
            rows = self.model.buscar(texto) if texto.strip() else self.model.listar()
            self._mostrar_filas(rows)
        except Exception as exc:
            self.handle_error(exc, "Error en búsqueda")

    def _mostrar_filas(self, rows: list[dict]):
        cols = ["id_detalle", "id_orden", "id_moto", "id_tipo_servicio", "tipo_servicio_nombre", "costo"]
        headings = {
            "id_detalle": "ID",
            "id_orden": "Orden #",
            "id_moto": "Moto",
            "id_tipo_servicio": "ID Tipo",
            "tipo_servicio_nombre": "Tipo de Servicio",
            "costo": "Costo",
        }
        tuples = [
            (
                r["id_detalle"],
                r["id_orden"],
                r["id_moto"],
                r["id_tipo_servicio"],
                r["tipo_servicio_nombre"],
                r["costo"],
            )
            for r in rows
        ]
        self.view.populate_treeview(cols, headings, tuples)

    def guardar(self, data: dict):
        try:
            id_orden = self.view.get_combobox_id("id_orden")
            id_tipo = self.view.get_combobox_id("id_tipo_servicio")
            id_det = data.get("id_detalle", "").strip()
            if id_det:
                self.model.actualizar(id_det, id_orden, id_tipo, data["costo"])
                self.view.show_info("Éxito", "Detalle actualizado correctamente.")
            else:
                self.model.crear(id_orden, id_tipo, data["costo"])
                self.view.show_info("Éxito", "Detalle registrado correctamente.")
            self.view.clear_fields()
            self.refrescar_tabla()
        except Exception as exc:
            self.handle_error(exc, "Validación / Base de datos")

    def eliminar(self, id_str: str):
        try:
            if not id_str.strip():
                self.view.show_warning("Atención", "Selecciona un detalle de la tabla.")
                return
            if not self.view.confirm_delete("¿Deseas eliminar este detalle?"):
                return
            self.model.eliminar(id_str)
            self.view.show_info("Éxito", "Detalle eliminado.")
            self.view.clear_fields()
            self.refrescar_tabla()
        except Exception as exc:
            self.handle_error(exc, "Error al eliminar")