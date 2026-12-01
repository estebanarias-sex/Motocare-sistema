from models.motocicleta_model import MotocicletaModel
from models.entities import Motocicleta
from views.console_view import ConsoleView
from utils.exceptions import ValidationError


class MotocicletaController:
    def __init__(self):
        self.model = MotocicletaModel()
        self.view = ConsoleView()

    def ejecutar(self):
        while True:
            opcion = self.view.mostrar_menu()

            if opcion == "1":
                res = self.model.listar_todas()
                if res["ok"]:
                    self.view.mostrar_lista(res["data"])
                else:
                    self.view.mostrar_mensaje(res["message"])

            elif opcion == "2":
                texto = self.view.pedir_texto("Ingrese marca, modelo, ID o nombre del propietario: ")
                res = self.model.buscar(texto)
                if res["ok"]:
                    self.view.mostrar_lista(res["data"])
                else:
                    self.view.mostrar_mensaje(res["message"])

            elif opcion == "3":
                try:
                    datos = self.view.pedir_datos_moto(es_actualizacion=False)
                    moto = Motocicleta(**datos)
                    res = self.model.insertar(moto)
                    self.view.mostrar_mensaje(res["message"])
                except ValueError:
                    self.view.mostrar_mensaje("Error de entrada: cilindraje, año, meses e ID propietario deben ser números enteros.")
                except ValidationError as e:
                    self.view.mostrar_mensaje(f"Error de validación: {e}")

            elif opcion == "4":
                try:
                    datos = self.view.pedir_datos_moto(es_actualizacion=True)
                    moto = Motocicleta(**datos)
                    res = self.model.actualizar(moto)
                    self.view.mostrar_mensaje(res["message"])
                except ValueError:
                    self.view.mostrar_mensaje("Error de entrada: revise que los campos numéricos sean enteros válidos.")
                except ValidationError as e:
                    self.view.mostrar_mensaje(f"Error de validación: {e}")

            elif opcion == "5":
                id_moto = self.view.pedir_texto("Ingrese el ID de la motocicleta a eliminar (ej. MOTO013): ").upper()
                res = self.model.eliminar(id_moto)
                self.view.mostrar_mensaje(res["message"])

            elif opcion == "0":
                self.view.mostrar_mensaje("Saliendo del sistema MotoCare...")
                break

            else:
                self.view.mostrar_mensaje("Opción no válida. Intente de nuevo.")