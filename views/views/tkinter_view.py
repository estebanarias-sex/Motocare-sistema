import tkinter as tk
from tkinter import ttk, messagebox


class MotoCareTkinterApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("MotoCare - Interfaz Gráfica (Tkinter)")
        self.root.geometry("620x420")
        self.root.resizable(False, False)

        self._construir_interfaz()

    def _construir_interfaz(self):
        titulo = ttk.Label(
            self.root,
            text="MotoCare — Módulo de Interfaz Gráfica",
            font=("Segoe UI", 14, "bold")
        )
        titulo.pack(pady=(12, 6))

        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=14, pady=10)

        pestana_ficha = ttk.Frame(notebook, padding=14)
        pestana_inspeccion = ttk.Frame(notebook, padding=14)
        pestana_resumen = ttk.Frame(notebook, padding=14)

        notebook.add(pestana_ficha, text="Ficha técnica")
        notebook.add(pestana_inspeccion, text="Revisión rápida")
        notebook.add(pestana_resumen, text="Resumen de sesión")

        self._armar_pestana_ficha(pestana_ficha)
        self._armar_pestana_inspeccion(pestana_inspeccion)
        self._armar_pestana_resumen(pestana_resumen)

    def _armar_pestana_ficha(self, frame):
        ttk.Label(frame, text="Código de moto:").grid(row=0, column=0, sticky="w", pady=5)
        self.entry_codigo = ttk.Entry(frame, width=28)
        self.entry_codigo.grid(row=0, column=1, pady=5, padx=8)

        ttk.Label(frame, text="Marca:").grid(row=1, column=0, sticky="w", pady=5)
        self.entry_marca = ttk.Entry(frame, width=28)
        self.entry_marca.grid(row=1, column=1, pady=5, padx=8)

        ttk.Label(frame, text="Cilindraje (cc):").grid(row=2, column=0, sticky="w", pady=5)
        self.entry_cc = ttk.Entry(frame, width=28)
        self.entry_cc.grid(row=2, column=1, pady=5, padx=8)

        ttk.Label(frame, text="Estado:").grid(row=3, column=0, sticky="w", pady=5)
        self.combo_estado = ttk.Combobox(
            frame,
            values=["Activa", "En mantenimiento", "Inactiva"],
            state="readonly",
            width=25
        )
        self.combo_estado.set("Activa")
        self.combo_estado.grid(row=3, column=1, pady=5, padx=8)

        self.var_garantia = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            frame,
            text="Garantía vigente",
            variable=self.var_garantia
        ).grid(row=4, column=1, sticky="w", pady=6)

        btn_frame = ttk.Frame(frame)
        btn_frame.grid(row=5, column=0, columnspan=2, pady=12)

        ttk.Button(btn_frame, text="Validar formulario", command=self.validar_ficha).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Limpiar campos", command=self.limpiar_ficha).pack(side="left", padx=5)

        self.lbl_estado_ficha = ttk.Label(frame, text="Estado: esperando datos.", foreground="#333")
        self.lbl_estado_ficha.grid(row=6, column=0, columnspan=2, pady=6)

    def _armar_pestana_inspeccion(self, frame):
        ttk.Label(frame, text="Nivel de aceite:").pack(anchor="w")
        self.scale_aceite = tk.Scale(frame, from_=0, to=100, orient="horizontal", length=300)
        self.scale_aceite.set(80)
        self.scale_aceite.pack(anchor="w", pady=(0, 10))

        self.var_frenos = tk.BooleanVar(value=True)
        self.var_luces = tk.BooleanVar(value=True)
        ttk.Checkbutton(frame, text="Frenos verificados", variable=self.var_frenos).pack(anchor="w")
        ttk.Checkbutton(frame, text="Luces y direccionales operativas", variable=self.var_luces).pack(anchor="w", pady=(0, 10))

        ttk.Button(frame, text="Calcular diagnóstico visual", command=self.calcular_diagnostico).pack(anchor="w")
        self.lbl_diagnostico = ttk.Label(frame, text="Diagnóstico: pendiente.", font=("Segoe UI", 10, "bold"))
        self.lbl_diagnostico.pack(anchor="w", pady=10)

    def _armar_pestana_resumen(self, frame):
        ttk.Label(frame, text="Notas rápidas del técnico:").pack(anchor="w")
        self.txt_notas = tk.Text(frame, width=62, height=8)
        self.txt_notas.pack(pady=6)

        ttk.Button(frame, text="Mostrar resumen en ventana", command=self.mostrar_resumen).pack(anchor="w")

    def validar_ficha(self):
        codigo = self.entry_codigo.get().strip()
        marca = self.entry_marca.get().strip()
        cc_texto = self.entry_cc.get().strip()

        if not codigo or not marca:
            messagebox.showwarning("Campos incompletos", "Ingresa al menos el código de moto y la marca.")
            return

        if not cc_texto.isdigit() or int(cc_texto) <= 0:
            messagebox.showerror("Dato inválido", "El cilindraje debe ser un número entero mayor que 0.")
            return

        garantia_txt = "Con garantía" if self.var_garantia.get() else "Sin garantía"
        self.lbl_estado_ficha.config(
            text=f"Formulario válido: {codigo} | {marca} ({cc_texto} cc) | {self.combo_estado.get()} | {garantia_txt}"
        )

    def limpiar_ficha(self):
        self.entry_codigo.delete(0, tk.END)
        self.entry_marca.delete(0, tk.END)
        self.entry_cc.delete(0, tk.END)
        self.combo_estado.set("Activa")
        self.var_garantia.set(True)
        self.lbl_estado_ficha.config(text="Campos limpiados.")

    def calcular_diagnostico(self):
        aceite = self.scale_aceite.get()
        if aceite >= 60 and self.var_frenos.get() and self.var_luces.get():
            mensaje = "Óptimo para circular"
        elif aceite >= 30:
            mensaje = "Revisar pronto en taller"
        else:
            mensaje = "Atención prioritaria requerida"
        self.lbl_diagnostico.config(text=f"Diagnóstico: {mensaje} (Aceite: {aceite}%)")

    def mostrar_resumen(self):
        notas = self.txt_notas.get("1.0", tk.END).strip() or "Sin notas adicionales."
        messagebox.showinfo("Resumen de sesión", f"Notas registradas:\n\n{notas}")


if __name__ == "__main__":
    ventana = tk.Tk()
    app = MotoCareTkinterApp(ventana)
    ventana.mainloop()