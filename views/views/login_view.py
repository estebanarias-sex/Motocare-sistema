from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox
from models.auth_models import AuthService


class LoginWindow(tk.Tk):
    def __init__(self, auth_service: AuthService | None = None):
        super().__init__()
        self.title("MotoCare — Iniciar Sesión")
        self.geometry("390x240")
        self.resizable(False, False)

        self.auth_service = auth_service or AuthService()
        self.authenticated_user: dict | None = None

        self._set_icon()
        self._build_ui()
        self.lift()
        self.focus_force()
        self.protocol("WM_DELETE_WINDOW", self._on_cancel)

    def _set_icon(self) -> None:
        base_dir = Path(__file__).resolve().parent.parent
        icon_file = base_dir / "assets" / "motocare.png"
        if icon_file.exists():
            try:
                from PIL import Image, ImageTk
                img = ImageTk.PhotoImage(Image.open(icon_file).resize((32, 32)))
                self.iconphoto(True, img)
                self._icon_img = img
            except Exception:
                pass

    def _build_ui(self):
        frame = ttk.Frame(self, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="Acceso a MotoCare", font=("Segoe UI", 13, "bold")).grid(
            row=0, column=0, columnspan=2, pady=(0, 14)
        )

        ttk.Label(frame, text="Usuario:").grid(row=1, column=0, sticky=tk.W, pady=6)
        self.user_entry = ttk.Entry(frame, width=26)
        self.user_entry.grid(row=1, column=1, sticky=tk.W, pady=6)
        self.user_entry.focus_set()

        ttk.Label(frame, text="Contraseña:").grid(row=2, column=0, sticky=tk.W, pady=6)
        self.pass_entry = ttk.Entry(frame, width=26, show="*")
        self.pass_entry.grid(row=2, column=1, sticky=tk.W, pady=6)
        self.pass_entry.bind("<Return>", lambda _e: self._on_login())

        btns = ttk.Frame(frame)
        btns.grid(row=3, column=0, columnspan=2, pady=(16, 0))
        ttk.Button(btns, text="Ingresar", command=self._on_login).pack(side=tk.LEFT, padx=6)
        ttk.Button(btns, text="Cancelar", command=self._on_cancel).pack(side=tk.LEFT, padx=6)

    def _on_login(self):
        try:
            user = self.auth_service.authenticate(self.user_entry.get(), self.pass_entry.get())
            self.authenticated_user = user
            self.destroy()
        except Exception as exc:
            messagebox.showerror("Acceso denegado", str(exc), parent=self)

    def _on_cancel(self):
        self.authenticated_user = None
        self.destroy()