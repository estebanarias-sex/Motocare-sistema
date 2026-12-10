class BaseController:
    """Clase base para controladores MVC (sin print ni input)."""

    def __init__(self, model=None, view=None):
        self.model = model
        self.view = view

    def set_view(self, view) -> None:
        self.view = view

    def format_db_or_model_error(self, exc: Exception) -> str:
        msg = str(exc)
        lower = msg.lower()
        if "duplicate entry" in lower or "1062" in lower:
            return "Ya existe un registro con ese dato único o identificador."
        if "foreign key constraint fails" in lower or "1452" in lower:
            return "El registro relacionado (llave foránea) no es válido o no existe."
        if "cannot delete or update a parent row" in lower or "1451" in lower:
            return "No se puede eliminar este registro porque está asociado a otros registros."
        return msg or "Ocurrió un error inesperado al procesar la solicitud."

    def handle_error(self, exc: Exception, title: str = "Error") -> None:
        if self.view:
            self.view.show_error(title, self.format_db_or_model_error(exc))