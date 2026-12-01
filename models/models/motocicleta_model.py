from models.base_model import BaseModel
from models.entities import Motocicleta


class MotocicletaModel(BaseModel):
    def listar_todas(self) -> dict:
        return self._listar("sp_ListarMotocicletas")

    def obtener(self, id_moto: str) -> dict:
        return self._obtener_por_id("sp_ObtenerMotocicleta", id_moto)

    def buscar(self, texto: str) -> dict:
        return self.db.execute_proc("sp_BuscarMotocicletas", (texto,))

    def insertar(self, moto: Motocicleta) -> dict:
        args = (
            moto.id_moto,
            moto.marca,
            moto.modelo,
            moto.cilindraje,
            moto.anio,
            moto.estado,
            moto.garantia_vigente,
            moto.garantia_meses,
            moto.ruta_imagen,
            moto.fecha_registro,
            moto.id_propietario,
        )
        return self.db.execute_proc("sp_InsertarMotocicleta", args)

    def actualizar(self, moto: Motocicleta) -> dict:
        args = (
            moto.id_moto,
            moto.marca,
            moto.modelo,
            moto.cilindraje,
            moto.anio,
            moto.estado,
            moto.garantia_vigente,
            moto.garantia_meses,
            moto.id_propietario,
        )
        return self.db.execute_proc("sp_ActualizarMotocicleta", args)

    def eliminar(self, id_moto: str) -> dict:
        return self._eliminar("sp_EliminarMotocicleta", id_moto)