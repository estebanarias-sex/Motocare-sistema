from models.database import Database


class BaseModel:
    def __init__(self):
        self.db = Database()

    def _listar(self, proc_name: str) -> dict:
        return self.db.execute_proc(proc_name)

    def _obtener_por_id(self, proc_name: str, item_id) -> dict:
        return self.db.execute_proc(proc_name, (item_id,))

    def _eliminar(self, proc_name: str, item_id) -> dict:
        return self.db.execute_proc(proc_name, (item_id,))