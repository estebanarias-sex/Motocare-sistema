import re
from datetime import date
from utils.exceptions import ValidationError


class Persona:
    def __init__(self, nombre: str, telefono: str, correo: str):
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str):
        if not valor or len(valor.strip()) < 3:
            raise ValidationError("El nombre debe tener al menos 3 caracteres.")
        self._nombre = valor.strip()

    @property
    def telefono(self) -> str:
        return self._telefono

    @telefono.setter
    def telefono(self, valor: str):
        if not valor or not valor.isdigit() or len(valor) < 7:
            raise ValidationError("El teléfono debe tener solo dígitos (mínimo 7).")
        self._telefono = valor

    @property
    def correo(self) -> str:
        return self._correo

    @correo.setter
    def correo(self, valor: str):
        patron = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if not valor or not re.match(patron, valor.strip()):
            raise ValidationError("El formato del correo electrónico no es válido.")
        self._correo = valor.strip()

    def to_dict(self) -> dict:
        return {
            "nombre": self.nombre,
            "telefono": self.telefono,
            "correo": self.correo,
        }

    def __str__(self) -> str:
        return f"{self.nombre} - {self.correo}"


class Propietario(Persona):
    def __init__(self, nombre: str, telefono: str, correo: str, id_ciudad: int, id_propietario: int = None):
        super().__init__(nombre, telefono, correo)
        self.id_propietario = id_propietario
        self.id_ciudad = id_ciudad

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update({
            "id_propietario": self.id_propietario,
            "id_ciudad": self.id_ciudad,
        })
        return data


class Vehiculo:
    def __init__(self, marca: str, modelo: str, anio: int):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio

    @property
    def marca(self) -> str:
        return self._marca

    @marca.setter
    def marca(self, valor: str):
        if not valor or len(valor.strip()) < 2:
            raise ValidationError("La marca es obligatoria.")
        self._marca = valor.strip()

    @property
    def modelo(self) -> str:
        return self._modelo

    @modelo.setter
    def modelo(self, valor: str):
        if not valor or len(valor.strip()) < 2:
            raise ValidationError("El modelo es obligatorio.")
        self._modelo = valor.strip()

    @property
    def anio(self) -> int:
        return self._anio

    @anio.setter
    def anio(self, valor: int):
        if not isinstance(valor, int) or valor < 1990 or valor > 2027:
            raise ValidationError("El año debe ser un número entre 1990 y 2027.")
        self._anio = valor


class Motocicleta(Vehiculo):
    def __init__(
        self,
        id_moto: str,
        marca: str,
        modelo: str,
        cilindraje: int,
        anio: int,
        estado: str,
        garantia_vigente: bool,
        garantia_meses: int,
        id_propietario: int,
        ruta_imagen: str = "assets/default_moto.png",
        fecha_registro: str = None,
    ):
        super().__init__(marca, modelo, anio)
        self.id_moto = id_moto
        self.cilindraje = cilindraje
        self.estado = estado
        self.garantia_vigente = bool(garantia_vigente)
        self.garantia_meses = garantia_meses
        self.id_propietario = id_propietario
        self.ruta_imagen = ruta_imagen
        self.fecha_registro = fecha_registro or str(date.today())

    @property
    def id_moto(self) -> str:
        return self._id_moto

    @id_moto.setter
    def id_moto(self, valor: str):
        if not valor or len(valor.strip()) < 4:
            raise ValidationError("El ID de la motocicleta es obligatorio (ej. MOTO013).")
        self._id_moto = valor.strip().upper()

    @property
    def cilindraje(self) -> int:
        return self._cilindraje

    @cilindraje.setter
    def cilindraje(self, valor: int):
        if not isinstance(valor, int) or valor <= 0:
            raise ValidationError("El cilindraje debe ser un entero positivo.")
        self._cilindraje = valor

    @property
    def estado(self) -> str:
        return self._estado

    @estado.setter
    def estado(self, valor: str):
        estados_validos = ("Activa", "En mantenimiento", "Inactiva")
        if valor not in estados_validos:
            raise ValidationError(f"Estado no válido. Use uno de: {estados_validos}")
        self._estado = valor

    @property
    def garantia_meses(self) -> int:
        return self._garantia_meses

    @garantia_meses.setter
    def garantia_meses(self, valor: int):
        if not isinstance(valor, int) or valor < 0:
            raise ValidationError("Los meses de garantía no pueden ser negativos.")
        self._garantia_meses = valor

    def to_dict(self) -> dict:
        return {
            "id_moto": self.id_moto,
            "marca": self.marca,
            "modelo": self.modelo,
            "cilindraje": self.cilindraje,
            "anio": self.anio,
            "estado": self.estado,
            "garantia_vigente": self.garantia_vigente,
            "garantia_meses": self.garantia_meses,
            "ruta_imagen": self.ruta_imagen,
            "fecha_registro": self.fecha_registro,
            "id_propietario": self.id_propietario,
        }

    def __str__(self) -> str:
        return f"[{self.id_moto}] {self.marca} {self.modelo} ({self.cilindraje}cc) - {self.estado}"