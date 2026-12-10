# Manual de Usuario — MotoCare (Sistema MVC con Tkinter)

## 1. Propósito de la aplicación y descripción del dominio
MotoCare es una aplicación de escritorio desarrollada en Python con arquitectura Modelo-Vista-Controlador (MVC) e interfaz gráfica en Tkinter sobre la base de datos relacional `motocare_db`. Su propósito es gestionar de forma centralizada propietarios, motocicletas y órdenes de servicio de un centro de mantenimiento de motocicletas, garantizando integridad de llaves foráneas mediante `Combobox`, búsquedas rápidas con procedimientos almacenados y gestión visual de fotografías con `Pillow`.

## 2. Requisitos e instalación
1. **Python 3.10+** y servidor **MySQL** (XAMPP).
2. Clonar el repositorio desde GitHub y abrir la carpeta en el entorno de desarrollo.
3. Crear y activar el entorno virtual:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1