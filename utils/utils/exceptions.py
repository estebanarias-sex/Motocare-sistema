class MotoCareError(Exception):
    """Excepción base del sistema MotoCare."""
    pass


class ValidationError(MotoCareError):
    """Se lanza cuando un dato no cumple las reglas de validación."""
    pass


class DatabaseError(MotoCareError):
    """Se lanza cuando ocurre un error controlado en base de datos."""
    pass