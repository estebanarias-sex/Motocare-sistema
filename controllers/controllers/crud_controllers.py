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