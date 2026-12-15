import mysql.connector
from mysql.connector import Error
from config import Config


class Database:
    def __init__(self):
        self.config = {
            "host": Config.DB_HOST,
            "port": Config.DB_PORT,
            "user": Config.DB_USER,
            "password": Config.DB_PASSWORD,
            "database": Config.DB_NAME,
        }

    def execute_proc(self, proc_name: str, args: tuple = ()) -> dict:
        conn = None
        cursor = None
        try:
            conn = mysql.connector.connect(**self.config)
            cursor = conn.cursor(dictionary=True)
            cursor.callproc(proc_name, args)

            resultados = []
            for result in cursor.stored_results():
                resultados.extend(result.fetchall())

            conn.commit()
            return {"ok": True, "data": resultados, "message": "Operación realizada con éxito."}
        except Error as e:
            if conn:
                conn.rollback()
            return {"ok": False, "data": [], "message": f"Error de base de datos: {e.msg}"}
        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()

    def execute_transaction(self, steps: list[tuple[str, tuple]]) -> dict:
        conn = None
        cursor = None
        try:
            conn = mysql.connector.connect(**self.config)
            conn.autocommit = False
            cursor = conn.cursor(dictionary=True)

            last_data = []
            for proc_name, args in steps:
                cursor.callproc(proc_name, args)
                resultados = []
                for result in cursor.stored_results():
                    resultados.extend(result.fetchall())
                if resultados:
                    last_data = resultados

            conn.commit()
            return {"ok": True, "data": last_data, "message": "Transacción completada con éxito."}
        except Exception as e:
            if conn:
                try:
                    conn.rollback()
                except Error:
                    pass
            msg = getattr(e, "msg", None) or str(e)
            return {"ok": False, "data": [], "message": f"Transacción revertida (ROLLBACK): {msg}"}
        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()