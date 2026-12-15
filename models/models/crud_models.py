from datetime import date
import re
from models.database import Database


class BaseDbRepository:
    def __init__(self):
        self.db = Database()

    def _call_proc(self, proc_name: str, params: tuple = (), fetch: bool = False):
        res = self.db.execute_proc(proc_name, params)
        if not res.get("ok", False):
            raise RuntimeError(res.get("message", "Error en la operación de base de datos."))
        return res.get("data", []) if fetch else []


class PropietarioRepository(BaseDbRepository):
    def listar_ciudades(self) -> list[tuple[int, str]]:
        rows = self._call_proc("sp_ListarCiudades", fetch=True)
        return [(r["id_ciudad"], r["nombre"]) for r in rows]

    def listar(self) -> list[dict]:
        return self._call_proc("sp_ListarPropietarios", fetch=True)

    def buscar(self, texto: str) -> list[dict]:
        return self._call_proc("sp_BuscarPropietarios", (texto.strip(),), fetch=True)

    def _validar(self, nombre: str, telefono: str, correo: str, id_ciudad: object):
        if not nombre or not nombre.strip():
            raise ValueError("El nombre del propietario es obligatorio.")
        if not telefono or not telefono.strip():
            raise ValueError("El teléfono es obligatorio.")
        if not correo or not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", correo.strip()):
            raise ValueError("Ingresa un correo electrónico válido.")
        if id_ciudad is None:
            raise ValueError("Debes seleccionar una ciudad válida.")

    def crear(self, nombre: str, telefono: str, correo: str, id_ciudad: int):
        self._validar(nombre, telefono, correo, id_ciudad)
        self._call_proc("sp_InsertarPropietario", (nombre.strip(), telefono.strip(), correo.strip(), int(id_ciudad)))

    def actualizar(self, id_propietario: int, nombre: str, telefono: str, correo: str, id_ciudad: int):
        if not id_propietario:
            raise ValueError("Selecciona un propietario para actualizar.")
        self._validar(nombre, telefono, correo, id_ciudad)
        self._call_proc(
            "sp_ActualizarPropietario",
            (int(id_propietario), nombre.strip(), telefono.strip(), correo.strip(), int(id_ciudad)),
        )

    def eliminar(self, id_propietario: int):
        if not id_propietario:
            raise ValueError("Selecciona un propietario para eliminar.")
        self._call_proc("sp_EliminarPropietario", (int(id_propietario),))


class MotocicletaRepository(BaseDbRepository):
    ESTADOS_VALIDOS = {"Activa", "En mantenimiento", "Inactiva"}

    def listar_propietarios(self) -> list[tuple[int, str]]:
        rows = self._call_proc("sp_ListarPropietarios", fetch=True)
        return [(r["id_propietario"], f"{r['nombre']} ({r['ciudad_nombre']})") for r in rows]

    def listar(self) -> list[dict]:
        return self._call_proc("sp_ListarMotocicletas", fetch=True)

    def buscar(self, texto: str) -> list[dict]:
        return self._call_proc("sp_BuscarMotocicletas", (texto.strip(),), fetch=True)

    def _validar(
        self,
        id_moto: str,
        marca: str,
        modelo: str,
        cilindraje_str: str,
        anio_str: str,
        estado: str,
        garantia_meses_str: str,
        fecha_str: str,
        id_propietario: object,
    ):
        if not id_moto or not id_moto.strip():
            raise ValueError("El ID/placa de la motocicleta es obligatorio.")
        if not marca or not marca.strip():
            raise ValueError("La marca es obligatoria.")
        if not modelo or not modelo.strip():
            raise ValueError("El modelo es obligatorio.")
        try:
            cilindraje = int(cilindraje_str)
            if cilindraje <= 0:
                raise ValueError
        except ValueError:
            raise ValueError("El cilindraje debe ser un número entero mayor a 0.")
        try:
            anio = int(anio_str)
            if anio < 1950 or anio > 2030:
                raise ValueError
        except ValueError:
            raise ValueError("El año debe estar entre 1950 y 2030.")
        if estado not in self.ESTADOS_VALIDOS:
            raise ValueError("Estado no válido. Usa Activa, En mantenimiento o Inactiva.")
        try:
            garantia_meses = int(garantia_meses_str)
            if garantia_meses < 0:
                raise ValueError
        except ValueError:
            raise ValueError("Los meses de garantía deben ser un entero igual o mayor a 0.")
        try:
            fecha_parsed = date.fromisoformat(fecha_str.strip())
        except ValueError:
            raise ValueError("La fecha de registro debe tener formato AAAA-MM-DD.")
        if id_propietario is None:
            raise ValueError("Debes seleccionar un propietario.")
        return cilindraje, anio, garantia_meses, fecha_parsed.isoformat(), int(id_propietario)

    def crear(
        self,
        id_moto: str,
        marca: str,
        modelo: str,
        cilindraje_str: str,
        anio_str: str,
        estado: str,
        garantia_vigente: bool,
        garantia_meses_str: str,
        ruta_imagen: str,
        fecha_str: str,
        id_propietario: object,
    ):
        cil, anio, meses, fecha_iso, prop_id = self._validar(
            id_moto, marca, modelo, cilindraje_str, anio_str, estado, garantia_meses_str, fecha_str, id_propietario
        )
        ruta_final = ruta_imagen.strip() if ruta_imagen and ruta_imagen.strip() else "assets/default_moto.png"
        self._call_proc(
            "sp_InsertarMotocicleta",
            (
                id_moto.strip().upper(),
                marca.strip(),
                modelo.strip(),
                cil,
                anio,
                estado,
                bool(garantia_vigente),
                meses,
                ruta_final,
                fecha_iso,
                prop_id,
            ),
        )

    def actualizar(
        self,
        id_moto: str,
        marca: str,
        modelo: str,
        cilindraje_str: str,
        anio_str: str,
        estado: str,
        garantia_vigente: bool,
        garantia_meses_str: str,
        ruta_imagen: str,
        id_propietario: object,
    ):
        cil, anio, meses, _, prop_id = self._validar(
            id_moto, marca, modelo, cilindraje_str, anio_str, estado, garantia_meses_str, "2026-01-01", id_propietario
        )
        ruta_final = ruta_imagen.strip() if ruta_imagen and ruta_imagen.strip() else "assets/default_moto.png"
        self._call_proc(
            "sp_ActualizarMotocicleta",
            (
                id_moto.strip().upper(),
                marca.strip(),
                modelo.strip(),
                cil,
                anio,
                estado,
                bool(garantia_vigente),
                meses,
                ruta_final,
                prop_id,
            ),
        )

    def eliminar(self, id_moto: str):
        if not id_moto or not id_moto.strip():
            raise ValueError("Selecciona una motocicleta para eliminar.")
        self._call_proc("sp_EliminarMotocicleta", (id_moto.strip(),))


class OrdenServicioRepository(BaseDbRepository):
    ESTADOS_ORDEN = {"Abierta", "En proceso", "Cerrada"}

    def listar_motos(self) -> list[tuple[str, str]]:
        rows = self._call_proc("sp_ListarMotocicletas", fetch=True)
        return [(r["id_moto"], f"{r['id_moto']} - {r['marca']} {r['modelo']}") for r in rows]

    def listar_mecanicos(self) -> list[tuple[int, str]]:
        rows = self._call_proc("sp_ListarMecanicos", fetch=True)
        return [(r["id_mecanico"], f"{r['nombre']} ({r['especialidad']})") for r in rows]

    def listar(self) -> list[dict]:
        return self._call_proc("sp_ListarOrdenesServicio", fetch=True)

    def buscar(self, texto: str) -> list[dict]:
        return self._call_proc("sp_BuscarOrdenesServicio", (texto.strip(),), fetch=True)

    def _validar(self, id_moto: object, id_mecanico: object, fecha_str: str, estado_orden: str):
        if not id_moto:
            raise ValueError("Debes seleccionar una motocicleta.")
        if not id_mecanico:
            raise ValueError("Debes seleccionar un mecánico.")
        try:
            fecha_parsed = date.fromisoformat(fecha_str.strip())
        except ValueError:
            raise ValueError("La fecha de orden debe tener formato AAAA-MM-DD.")
        if estado_orden not in self.ESTADOS_ORDEN:
            raise ValueError("Estado de orden no válido (Abierta, En proceso o Cerrada).")
        return str(id_moto), int(id_mecanico), fecha_parsed.isoformat(), estado_orden

    def crear(self, id_moto: object, id_mecanico: object, fecha_str: str, estado_orden: str):
        moto_id, mec_id, fecha_iso, estado = self._validar(id_moto, id_mecanico, fecha_str, estado_orden)
        self._call_proc("sp_InsertarOrdenServicio", (moto_id, mec_id, fecha_iso, estado))

    def actualizar(self, id_orden_str: str, id_moto: object, id_mecanico: object, fecha_str: str, estado_orden: str):
        if not id_orden_str or not str(id_orden_str).strip().isdigit():
            raise ValueError("Selecciona una orden de servicio para actualizar.")
        moto_id, mec_id, fecha_iso, estado = self._validar(id_moto, id_mecanico, fecha_str, estado_orden)
        self._call_proc("sp_ActualizarOrdenServicio", (int(id_orden_str), moto_id, mec_id, fecha_iso, estado))

    def eliminar(self, id_orden_str: str):
        if not id_orden_str or not str(id_orden_str).strip().isdigit():
            raise ValueError("Selecciona una orden de servicio para eliminar.")
        self._call_proc("sp_EliminarOrdenServicio", (int(id_orden_str),))

class CiudadRepository(BaseDbRepository):
    def listar(self) -> list[dict]:
        return self._call_proc("sp_ListarCiudades", fetch=True)

    def buscar(self, texto: str) -> list[dict]:
        return self._call_proc("sp_BuscarCiudades", (texto.strip(),), fetch=True)

    def _validar(self, nombre: str):
        if not nombre or not nombre.strip():
            raise ValueError("El nombre de la ciudad es obligatorio.")

    def crear(self, nombre: str):
        self._validar(nombre)
        self._call_proc("sp_InsertarCiudad", (nombre.strip(),))

    def actualizar(self, id_ciudad: int, nombre: str):
        if not id_ciudad:
            raise ValueError("Selecciona una ciudad para actualizar.")
        self._validar(nombre)
        self._call_proc("sp_ActualizarCiudad", (int(id_ciudad), nombre.strip()))

    def eliminar(self, id_ciudad: int):
        if not id_ciudad:
            raise ValueError("Selecciona una ciudad para eliminar.")
        self._call_proc("sp_EliminarCiudad", (int(id_ciudad),))


class MecanicoRepository(BaseDbRepository):
    def listar(self) -> list[dict]:
        return self._call_proc("sp_ListarMecanicos", fetch=True)

    def buscar(self, texto: str) -> list[dict]:
        return self._call_proc("sp_BuscarMecanicos", (texto.strip(),), fetch=True)

    def _validar(self, nombre: str, especialidad: str):
        if not nombre or not nombre.strip():
            raise ValueError("El nombre del mecánico es obligatorio.")
        if not especialidad or not especialidad.strip():
            raise ValueError("La especialidad del mecánico es obligatoria.")

    def crear(self, nombre: str, especialidad: str, activo: bool):
        self._validar(nombre, especialidad)
        self._call_proc("sp_InsertarMecanico", (nombre.strip(), especialidad.strip(), bool(activo)))

    def actualizar(self, id_mecanico: int, nombre: str, especialidad: str, activo: bool):
        if not id_mecanico:
            raise ValueError("Selecciona un mecánico para actualizar.")
        self._validar(nombre, especialidad)
        self._call_proc("sp_ActualizarMecanico", (int(id_mecanico), nombre.strip(), especialidad.strip(), bool(activo)))

    def eliminar(self, id_mecanico: int):
        if not id_mecanico:
            raise ValueError("Selecciona un mecánico para eliminar.")
        self._call_proc("sp_EliminarMecanico", (int(id_mecanico),))


class TipoServicioRepository(BaseDbRepository):
    def listar(self) -> list[dict]:
        return self._call_proc("sp_ListarTiposServicio", fetch=True)

    def buscar(self, texto: str) -> list[dict]:
        return self._call_proc("sp_BuscarTiposServicio", (texto.strip(),), fetch=True)

    def _validar(self, nombre: str, precio_base_str: str):
        if not nombre or not nombre.strip():
            raise ValueError("El nombre del tipo de servicio es obligatorio.")
        try:
            precio = float(str(precio_base_str).strip())
            if precio <= 0:
                raise ValueError
        except ValueError:
            raise ValueError("El precio base debe ser un número mayor a 0.")
        return round(precio, 2)

    def crear(self, nombre: str, precio_base_str: str):
        precio = self._validar(nombre, precio_base_str)
        self._call_proc("sp_InsertarTipoServicio", (nombre.strip(), precio))

    def actualizar(self, id_tipo_servicio: int, nombre: str, precio_base_str: str):
        if not id_tipo_servicio:
            raise ValueError("Selecciona un tipo de servicio para actualizar.")
        precio = self._validar(nombre, precio_base_str)
        self._call_proc("sp_ActualizarTipoServicio", (int(id_tipo_servicio), nombre.strip(), precio))

    def eliminar(self, id_tipo_servicio: int):
        if not id_tipo_servicio:
            raise ValueError("Selecciona un tipo de servicio para eliminar.")
        self._call_proc("sp_EliminarTipoServicio", (int(id_tipo_servicio),))


class DetalleMantenimientoRepository(BaseDbRepository):
    def listar_ordenes(self) -> list[tuple[int, str]]:
        rows = self._call_proc("sp_ListarOrdenesServicio", fetch=True)
        return [(r["id_orden"], f"Orden #{r['id_orden']} ({r['id_moto']})") for r in rows]

    def listar_tipos_servicio(self) -> list[tuple[int, str]]:
        rows = self._call_proc("sp_ListarTiposServicio", fetch=True)
        return [(r["id_tipo_servicio"], f"{r['nombre']} (${r['precio_base']})") for r in rows]

    def listar(self) -> list[dict]:
        return self._call_proc("sp_ListarDetalleMantenimientos", fetch=True)

    def buscar(self, texto: str) -> list[dict]:
        return self._call_proc("sp_BuscarDetalleMantenimientos", (texto.strip(),), fetch=True)

    def _validar(self, id_orden: object, id_tipo_servicio: object, costo_str: str):
        if not id_orden:
            raise ValueError("Debes seleccionar una orden de servicio.")
        if not id_tipo_servicio:
            raise ValueError("Debes seleccionar un tipo de servicio.")
        try:
            costo = float(str(costo_str).strip())
            if costo <= 0:
                raise ValueError
        except ValueError:
            raise ValueError("El costo debe ser un número mayor a 0.")
        return int(id_orden), int(id_tipo_servicio), round(costo, 2)

    def crear(self, id_orden: object, id_tipo_servicio: object, costo_str: str):
        orden_id, tipo_id, costo = self._validar(id_orden, id_tipo_servicio, costo_str)
        self._call_proc("sp_InsertarDetalleMantenimiento", (orden_id, tipo_id, costo))

    def actualizar(self, id_detalle_str: str, id_orden: object, id_tipo_servicio: object, costo_str: str):
        if not id_detalle_str or not str(id_detalle_str).strip().isdigit():
            raise ValueError("Selecciona un detalle para actualizar.")
        orden_id, tipo_id, costo = self._validar(id_orden, id_tipo_servicio, costo_str)
        self._call_proc("sp_ActualizarDetalleMantenimiento", (int(id_detalle_str), orden_id, tipo_id, costo))

    def eliminar(self, id_detalle_str: str):
        if not id_detalle_str or not str(id_detalle_str).strip().isdigit():
            raise ValueError("Selecciona un detalle para eliminar.")
        self._call_proc("sp_EliminarDetalleMantenimiento", (int(id_detalle_str),))