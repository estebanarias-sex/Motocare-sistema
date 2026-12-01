class ConsoleView:
    @staticmethod
    def mostrar_menu() -> str:
        print("\n=== SISTEMA MOTOCARE - CONSOLA ===")
        print("1. Listar todas las motocicletas")
        print("2. Buscar motocicleta por texto")
        print("3. Registrar nueva motocicleta")
        print("4. Actualizar motocicleta")
        print("5. Eliminar motocicleta")
        print("0. Salir")
        return input("Seleccione una opción: ").strip()

    @staticmethod
    def mostrar_lista(registros: list):
        if not registros:
            print("\n[Info] No se encontraron motocicletas.")
            return
        print("\n--- LISTADO DE MOTOCICLETAS ---")
        for r in registros:
            print(
                f"ID: {r['id_moto']} | {r['marca']} {r['modelo']} ({r['cilindraje']}cc) | "
                f"Año: {r['anio']} | Estado: {r['estado']} | "
                f"Propietario: {r.get('propietario_nombre', r['id_propietario'])}"
            )

    @staticmethod
    def pedir_datos_moto(es_actualizacion: bool = False) -> dict:
        titulo = "ACTUALIZAR MOTOCICLETA" if es_actualizacion else "REGISTRAR MOTOCICLETA"
        print(f"\n--- {titulo} ---")
        id_moto = input("Código ID (ej. MOTO013): ").strip()
        marca = input("Marca: ").strip()
        modelo = input("Modelo: ").strip()
        cilindraje = int(input("Cilindraje (cc): ").strip())
        anio = int(input("Año: ").strip())
        estado = input("Estado (Activa / En mantenimiento / Inactiva): ").strip()
        garantia_vig = input("¿Garantía vigente? (s/n): ").strip().lower() == "s"
        garantia_meses = int(input("Meses de garantía: ").strip())
        id_propietario = int(input("ID del propietario (1 a 12): ").strip())

        return {
            "id_moto": id_moto,
            "marca": marca,
            "modelo": modelo,
            "cilindraje": cilindraje,
            "anio": anio,
            "estado": estado,
            "garantia_vigente": garantia_vig,
            "garantia_meses": garantia_meses,
            "id_propietario": id_propietario,
        }

    @staticmethod
    def pedir_texto(mensaje: str) -> str:
        return input(mensaje).strip()

    @staticmethod
    def mostrar_mensaje(mensaje: str):
        print(f"\n>> {mensaje}")