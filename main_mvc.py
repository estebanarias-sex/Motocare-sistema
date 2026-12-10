from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox
from models.database import Database
from models.crud_models import PropietarioRepository, MotocicletaRepository, OrdenServicioRepository
from controllers.crud_controllers import PropietarioController, MotocicletaController, OrdenServicioController
from views.crud_views import PropietariosView, MotocicletasView, OrdenesServicioView


class MotoCareApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("MotoCare — Gestión MVC")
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

        self._init_modules()

    def _init_modules(self):
        prop_ctrl = PropietarioController(PropietarioRepository())
        prop_view = PropietariosView(self.notebook, prop_ctrl)
        prop_ctrl.set_view(prop_view)
        self.notebook.add(prop_view, text="Propietarios")
        prop_ctrl.cargar_datos_iniciales()

        moto_ctrl = MotocicletaController(MotocicletaRepository())
        moto_view = MotocicletasView(self.notebook, moto_ctrl)
        moto_ctrl.set_view(moto_view)
        self.notebook.add(moto_view, text="Motocicletas")
        moto_ctrl.cargar_datos_iniciales()

        orden_ctrl = OrdenServicioController(OrdenServicioRepository())
        orden_view = OrdenesServicioView(self.notebook, orden_ctrl)
        orden_ctrl.set_view(orden_view)
        self.notebook.add(orden_view, text="Órdenes de Servicio")
        orden_ctrl.cargar_datos_iniciales()

    def _set_icon(self) -> None:
        base_dir = Path(__file__).resolve().parent
        for rel in ("assets/motocare.ico", "assets/motocare.png"):
            icon_file = base_dir / rel
            if icon_file.exists():
                try:
                    if icon_file.suffix.lower() == ".ico":
                        self.iconbitmap(str(icon_file))
                    else:
                        img = tk.PhotoImage(file=str(icon_file))
                        self.iconphoto(False, img)
                        self._icon_img = img
                    break
                except Exception:
                    pass

    def _verify_database(self) -> bool:
        try:
            db = Database()
            res = db.execute_proc("sp_ListarCiudades", ())
            return bool(res and res.get("ok"))
        except Exception:
            return False


if __name__ == "__main__":
    app = MotoCareApp()
    app.mainloop()