import tkinter as tk
from tkinter import ttk, messagebox, filedialog


class BaseView(ttk.Frame):
    """Clase base para vistas CRUD en Tkinter (sin SQL directo)."""

    def __init__(self, parent, controller=None):
        super().__init__(parent, padding=10)
        self.controller = controller
        self.entries: dict[str, tk.Widget] = {}
        self._combo_maps: dict[str, dict[str, object]] = {}
        self.tree: ttk.Treeview | None = None

    def show_info(self, title: str, message: str) -> None:
        messagebox.showinfo(title, message, parent=self)

    def show_warning(self, title: str, message: str) -> None:
        messagebox.showwarning(title, message, parent=self)

    def show_error(self, title: str, message: str) -> None:
        messagebox.showerror(title, message, parent=self)

    def confirm_delete(self, message: str = "¿Seguro que deseas eliminar el registro seleccionado?") -> bool:
        return messagebox.askyesno("Confirmar eliminación", message, parent=self)

    def select_image_file(self) -> str:
        return filedialog.askopenfilename(
            parent=self,
            title="Seleccionar imagen",
            filetypes=[
                ("Imágenes", "*.png *.jpg *.jpeg *.gif *.bmp *.webp"),
                ("Todos los archivos", "*.*"),
            ],
        )

    def set_combobox_options(self, field_name: str, items: list[tuple[object, str]]) -> None:
        """Carga un Combobox con pares (id_bd, texto_visible)."""
        widget = self.entries.get(field_name)
        if not isinstance(widget, ttk.Combobox):
            return
        mapping: dict[str, object] = {}
        labels: list[str] = []
        for item_id, label in items:
            texto = str(label)
            mapping[texto] = item_id
            labels.append(texto)
        self._combo_maps[field_name] = mapping
        widget["values"] = labels
        if labels:
            widget.set(labels[0])
        else:
            widget.set("")

    def get_combobox_id(self, field_name: str) -> object:
        widget = self.entries.get(field_name)
        if not isinstance(widget, ttk.Combobox):
            return None
        current_text = widget.get().strip()
        return self._combo_maps.get(field_name, {}).get(current_text)

    def set_combobox_by_id(self, field_name: str, target_id: object) -> None:
        widget = self.entries.get(field_name)
        if not isinstance(widget, ttk.Combobox):
            return
        mapping = self._combo_maps.get(field_name, {})
        for label, item_id in mapping.items():
            if str(item_id) == str(target_id):
                widget.set(label)
                return
        widget.set("")

    def clear_fields(self) -> None:
        for name, widget in self.entries.items():
            if isinstance(widget, ttk.Combobox):
                vals = widget["values"]
                widget.set(vals[0] if vals else "")
            elif isinstance(widget, tk.Entry):
                widget.config(state="normal")
                widget.delete(0, tk.END)
            elif isinstance(widget, tk.Text):
                widget.delete("1.0", tk.END)

    def populate_treeview(self, columns: list[str], headings: dict[str, str], rows: list[tuple]) -> None:
        if not self.tree:
            return
        self.tree["columns"] = columns
        self.tree["show"] = "headings"
        for col in columns:
            self.tree.heading(col, text=headings.get(col, col))
            self.tree.column(col, width=140, anchor=tk.CENTER)
        for item in self.tree.get_children():
            self.tree.delete(item)
        for row in rows:
            self.tree.insert("", tk.END, values=row)

    def get_selected_row_values(self) -> tuple | None:
        if not self.tree:
            return None
        selected = self.tree.selection()
        if not selected:
            return None
        return tuple(self.tree.item(selected[0], "values"))