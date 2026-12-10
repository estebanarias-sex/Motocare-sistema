# MotoCare — Sistema de Gestión de Motocicletas

**MotoCare** es un sistema de gestión para taller y registro de motocicletas desarrollado en **Python** con **Programación Orientada a Objetos (POO)**, arquitectura **Modelo-Vista-Controlador (MVC)** y conexión a **MySQL** (`motocare_db`) mediante procedimientos almacenados.

Incluye la aplicación gráfica principal en **Tkinter** con arquitectura **MVC** (`main_mvc.py`), pestañas (`Notebook`), operaciones CRUD, `Combobox` cargados desde la base de datos y manejo de imágenes con **Pillow**, además de la aplicación por consola (`main_consola.py`).

## Estructura del Proyecto

- `main_mvc.py`: punto de entrada de la interfaz gráfica MVC con Tkinter y Pillow.
- `main_consola.py`: punto de entrada de la aplicación por consola.
- `config.py`: carga de variables de entorno y parámetros de configuración.
- `controllers/`: clase base (`base_controller.py`) y controladores de módulos (`crud_controllers.py`, `motocicleta_controller.py`).
- `models/`: conexión a MySQL (`database.py`), entidades (`entities.py`), modelos base/específicos y repositorios/validaciones (`crud_models.py`).
- `views/`: clase base (`base_view.py`), vistas CRUD en Tkinter (`crud_views.py`) y vista de consola (`console_view.py`).
- `utils/`: utilidades (incluyendo manejo de imágenes con Pillow) y excepciones de validación.
- `sql/`: scripts y procedimientos almacenados para `motocare_db`.
- `assets/`: ícono de la aplicación (`motocare.png` / `.ico`) y carpeta `imagenes/` con imágenes de ejemplo y cargadas desde la app.
- `MANUAL_USUARIO.md`: manual de usuario con capturas de pantalla y solución de errores frecuentes.
- `.env.example`: plantilla de variables de entorno (el archivo `.env` real se excluye con `.gitignore`).
- `requirements.txt`: dependencias del proyecto (`mysql-connector-python`, `python-dotenv`, `pillow`).

## Nota sobre la capa Modelo

Para esta entrega se reutilizó la lógica y reglas de validación del Modelo y se adaptó el acceso a datos para centralizar la ejecución de procedimientos almacenados mediante `Database.execute_proc`, incorporando los métodos requeridos por las vistas y controladores de la interfaz gráfica.

## Requisitos Previos

- **Python 3.10+** (con `tkinter` habilitado).
- **MySQL / MariaDB** (por ejemplo, mediante XAMPP/phpMyAdmin o servidor local) con la base de datos `motocare_db` y sus procedimientos almacenados creados.
- **Git** para clonar y actualizar el repositorio.

## Instalación

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/estebanarias-sex/Motocare-sistema.git](https://github.com/estebanarias-sex/Motocare-sistema.git)
   cd Motocare-sistema