from datetime import date
from models.database import Database


class MaestroDetalleOrdenRepository:
    IVA_RATE = 0.0  # Cambia a 0.19 si deseas aplicar 19% de IVA

    def __init__(self):
        self.db = Database()

    def listar_motos(self) -> list[tuple[str, str]]:
        res = self.db.execute_proc("sp_ListarMotocicletas", ())
        if not res.get("ok"):
            raise RuntimeError(res.get("message", "Error al listar motocicletas."))
        return [(r["id_moto"], f"{r['id_moto']} - {r['marca']} {r['modelo']}") for r in res.get("data", [])]

    def listar_mecanicos_activos(self) -> list[tuple[int, str]]:
        res = self.db.execute_proc("sp_ListarMecanicos", ())
        if not res.get("ok"):
            raise RuntimeError(res.get("message", "Error al listar mecánicos."))
        activos = [r for r in res.get("data", []) if r.get("activo")]
        return [(r["id_mecanico"], f"{r['nombre']} ({r['especialidad']})") for r in activos]

    def listar_tipos_servicio(self) -> list[dict]:
        res = self.db.execute_proc("sp_ListarTiposServicio", ())
        if not res.get("ok"):
            raise RuntimeError(res.get("message", "Error al listar tipos de servicio."))
        return res.get("data", [])

    def calcular_totales(self, items: list[dict]) -> dict:
        if not items:
            return {"subtotal": 0.0, "impuesto": 0.0, "total": 0.0}
        subtotal = sum(float(it["subtotal"]) for it in items)
        impuesto = round(subtotal * self.IVA_RATE, 2)
        total = round(subtotal + impuesto, 2)
        return {
            "subtotal": round(subtotal, 2),
            "impuesto": impuesto,
            "total": total,
        }

    def construir_linea(self, servicio: dict, cantidad_str: str) -> dict:
        if not servicio:
            raise ValueError("Debes seleccionar un tipo de servicio.")
        try:
            cantidad = int(str(cantidad_str).strip())
            if cantidad <= 0:
                raise ValueError
        except ValueError:
            raise ValueError("La cantidad debe ser un número entero mayor a 0.")

        precio_unitario = float(servicio["precio_base"])
        subtotal = round(precio_unitario * cantidad, 2)
        return {
            "id_tipo_servicio": int(servicio["id_tipo_servicio"]),
            "servicio_nombre": servicio["nombre"],
            "cantidad": cantidad,
            "precio_unitario": round(precio_unitario, 2),
            "subtotal": subtotal,
        }

    def guardar_orden_atomica(
        self,
        id_moto: object,
        id_mecanico: object,
        fecha_str: str,
        estado_orden: str,
        items: list[dict],
        simular_fallo: bool = False,
    ) -> int:
        if not id_moto:
            raise ValueError("Debes seleccionar una motocicleta.")
        if not id_mecanico:
            raise ValueError("Debes seleccionar un mecánico.")
        try:
            fecha_iso = date.fromisoformat((fecha_str or "").strip()).isoformat()
        except ValueError:
            raise ValueError("La fecha debe tener formato AAAA-MM-DD.")
        if estado_orden not in {"Abierta", "En proceso", "Cerrada"}:
            raise ValueError("Estado de orden no válido.")
        if not items:
            raise ValueError("Debes agregar al menos una línea de servicio al detalle.")

        # Paso 1: insertar encabezado y obtener id_orden dentro de la misma transacción
        # Nota: execute_proc se usa para leer el LAST_INSERT_ID solo si no hay transacción abierta,
        # pero para atomicidad estricta ejecutamos encabezado + detalle en una sola conexión/transacción.
        conn = None
        cursor = None
        try:
            import mysql.connector
            from mysql.connector import Error

            conn = mysql.connector.connect(**self.db.config)
            conn.autocommit = False
            cursor = conn.cursor(dictionary=True)

            cursor.callproc(
                "sp_InsertarOrdenEncabezado",
                (str(id_moto), int(id_mecanico), fecha_iso, estado_orden),
            )
            id_orden = None
            for result in cursor.stored_results():
                rows = result.fetchall()
                if rows and "id_orden" in rows[0]:
                    id_orden = int(rows[0]["id_orden"])
            for _ in cursor.stored_results():
                pass

            if not id_orden:
                raise RuntimeError("No se pudo obtener el ID de la orden creada.")

            for idx, item in enumerate(items, start=1):
                if simular_fallo and idx == len(items):
                    raise RuntimeError(
                        f"Fallo simulado en la línea #{idx} ({item['servicio_nombre']}) para probar ROLLBACK."
                    )
                # Guardamos cada unidad/línea en detalle_mantenimientos según el esquema actual
                for _ in range(int(item["cantidad"])):
                    cursor.callproc(
                        "sp_InsertarDetalleMantenimiento",
                        (id_orden, int(item["id_tipo_servicio"]), float(item["precio_unitario"])),
                    )
                    for _ in cursor.stored_results():
                        pass

            cursor.callproc("sp_MarcarMotoEnMantenimiento", (str(id_moto),))
            for _ in cursor.stored_results():
                pass

            conn.commit()
            return id_orden
        except Exception as exc:
            if conn:
                try:
                    conn.rollback()
                except Exception:
                    pass
            msg = getattr(exc, "msg", None) or str(exc)
            raise RuntimeError(f"ROLLBACK ejecutado — no se guardó la orden: {msg}")
        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()

    def consultar_ordenes_por_fecha(self, fecha_inicio_str: str, fecha_fin_str: str) -> list[dict]:
        try:
            f_ini = date.fromisoformat((fecha_inicio_str or "").strip()).isoformat()
            f_fin = date.fromisoformat((fecha_fin_str or "").strip()).isoformat()
        except ValueError:
            raise ValueError("Las fechas del filtro deben tener formato AAAA-MM-DD.")
        if f_ini > f_fin:
            raise ValueError("La fecha de inicio no puede ser mayor que la fecha final.")

        res = self.db.execute_proc("sp_ConsultarOrdenesPorFecha", (f_ini, f_fin))
        if not res.get("ok"):
            raise RuntimeError(res.get("message", "Error al consultar órdenes por fecha."))
        return res.get("data", [])

    def obtener_detalle_orden(self, id_orden: int) -> list[dict]:
        res = self.db.execute_proc("sp_ObtenerDetallePorOrden", (int(id_orden),))
        if not res.get("ok"):
            raise RuntimeError(res.get("message", "Error al consultar el detalle de la orden."))
        return res.get("data", [])