# MotoCare — Sistema de Gestión de Motocicletas

**MotoCare** es un sistema desarrollado en **Python** con enfoque de **Programación Orientada a Objetos (POO)**, arquitectura modular por capas y conexión a base de datos **MySQL** (`motocare_db`) mediante procedimientos almacenados. Incluye una aplicación por consola con operaciones CRUD y validación de datos, además de un módulo de interfaz gráfica en **Tkinter** con pestañas, formularios, botones y funciones de apoyo (sin CRUD).

## Estructura del Proyecto

El proyecto está organizado en módulos diferenciados para separar responsabilidades y facilitar el mantenimiento:

- `main_consola.py`: punto de entrada principal de la aplicación por consola.
- `config.py`: carga de variables de entorno y parámetros de configuración.
- `controllers/`: coordinación del flujo principal y manejo de excepciones (`motocicleta_controller.py`).
- `models/`: clases orientadas a objetos (`entities.py`), lógica de persistencia (`base_model.py`, `motocicleta_model.py`) y conexión a MySQL (`database.py`).
- `views/`: interfaces de usuario por consola (`console_view.py`) y ventana gráfica con pestañas, formularios y botones (`tkinter_view.py`).
- `utils/`: utilidades y excepciones personalizadas de validación.
- `sql/`: scripts y procedimientos almacenados para la base de datos `motocare_db`.
- `.env.example`: plantilla de variables de entorno (el archivo `.env` real se excluye mediante `.gitignore`).

## Requisitos Previos

- **Python 3.10+** (con `tkinter` habilitado).
- **MySQL / MariaDB** (por ejemplo, mediante XAMPP/phpMyAdmin o servidor local) con la base de datos `motocare_db` creada y sus procedimientos almacenados cargados.
- **Git** para clonar y gestionar el repositorio.

## Instalación

1. **Clonar el repositorio:**
   ```bash
   git clone <URL_DE_TU_REPOSITORIO>
   cd <NOMBRE_DE_LA_CARPETA>