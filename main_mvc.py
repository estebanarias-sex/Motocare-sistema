from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox
from models.database import Database
from models.auth_models import AuthService
from views.login_view import LoginWindow
from models.crud_models import (
    PropietarioRepository,
    MotocicletaRepository,
    OrdenServicioRepository,
    CiudadRepository,
    MecanicoRepository,
    TipoServicioRepository,
    DetalleMantenimientoRepository,
)
from controllers.crud_controllers import (
    PropietarioController,
    MotocicletaController,
    OrdenServicioController,
    CiudadController,
    MecanicoController,
    TipoServicioController,
    DetalleMantenimientoController,
)
from views.crud_views import (
    PropietariosView,
    MotocicletasView,
    OrdenesServicioView,
    CiudadesView,
    MecanicosView,
    TiposServicioView,
    DetalleMantenimientoView,
)
from models.maestro_detalle_models import MaestroDetalleOrdenRepository
from controllers.maestro_detalle_controller import MaestroDetalleController
from views.maestro_detalle_view import MaestroDetalleView


class MotoCareApp(tk.Tk):
    def __init__(self, current_user: dict):
        super().__init__()
        self.current_user = current_user
        rol = current_user.get("rol", "operador")
        nombre = current_user.get("nombre_completo", current_user.get("username", ""))

        self.title(f"MotoCare — Gestión MVC | {nombre} ({rol})")
        self.geometry("1180x700")
        self.minsize(980, 620)

        self._set_icon()

        if not self._verify_database():
            messagebox.showwarning(
                "Conexión a base de datos",
                "No se pudo conectar a motocare_db al iniciar.\n"
                "Verifica que MySQL esté activo en XAMPP y que .env esté configurado.",
                parent=self,
            )

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self._init_modules(rol)

    def _init_modules(self, rol: str):
        todos_modulos = [
            (
                "Maestro-Detalle / Consultas",
                MaestroDetalleOrdenRepository,
                MaestroDetalleController,
                MaestroDetalleView,
                {"admin", "operador"},
            ),
            ("Propietarios", PropietarioRepository, PropietarioController, PropietariosView, {"admin"}),
            ("Motocicletas", MotocicletaRepository, MotocicletaController, MotocicletasView, {"admin", "operador"}),
            ("Órdenes de Servicio", OrdenServicioRepository, OrdenServicioController, OrdenesServicioView, {"admin", "operador"}),
            ("Ciudades", CiudadRepository, CiudadController, CiudadesView, {"admin"}),
            ("Mecánicos", MecanicoRepository, MecanicoController, MecanicosView, {"admin"}),
            ("Tipos de Servicio", TipoServicioRepository, TipoServicioController, TiposServicioView, {"admin"}),
            ("Detalle Mantenimientos", DetalleMantenimientoRepository, DetalleMantenimientoController, DetalleMantenimientoView, {"admin", "operador"}),
        ]

        for titulo, repo_cls, ctrl_cls, view_cls, roles_permitidos in todos_modulos:
            if rol not in roles_permitidos:
                continue
            ctrl = ctrl_cls(repo_cls())
            view = view_cls(self.notebook, ctrl)
            ctrl.set_view(view)
            self.notebook.add(view, text=titulo)
            ctrl.cargar_datos_iniciales()

    def _set_icon(self) -> None:
        base_dir = Path(__file__).resolve().parent
        icon_file = base_dir / "assets" / "motocare.png"
        if icon_file.exists():
            try:
                from PIL import Image, ImageTk
                img = ImageTk.PhotoImage(Image.open(icon_file).resize((32, 32)))
                self.iconphoto(True, img)
                self._icon_img = img
            except Exception as e:
                print(f"No se pudo cargar el ícono: {e}")

    def _verify_database(self) -> bool:
        try:
            db = Database()
            res = db.execute_proc("sp_ListarCiudades", ())
            return bool(res and res.get("ok"))
        except Exception:
            return False


def main():
    login = LoginWindow(AuthService())
    login.mainloop()
    user = login.authenticated_user

    if not user:
        return

    app = MotoCareApp(user)
    app.mainloop()


if __name__ == "__main__":
    main()