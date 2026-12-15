# MotoCare — Sistema de Gestión de Mantenimiento de Motocicletas (MVC)

Aplicación de escritorio desarrollada en **Python** bajo el patrón arquitectónico **Modelo-Vista-Controlador (MVC)** con interfaz gráfica en **Tkinter** y **Pillow**, conectada a una base de datos **MySQL (`motocare_db`)** mediante procedimientos almacenados, transacciones atómicas (`COMMIT` / `ROLLBACK`), control de acceso por roles y exportación de reportes en **PDF** y **Excel**.

---

## Estructura del Proyecto

```text
MotoCare/
├── assets/
│   ├── motocare.png               # Ícono principal y logotipo de reportes PDF
│   └── imagenes/                  # Fotografías de motocicletas cargadas desde la app
├── controllers/
│   ├── base_controller.py         # Controlador base con manejo centralizado de errores
│   ├── crud_controllers.py        # Controladores de los 7 módulos/tablas
│   └── maestro_detalle_controller.py  # Controlador maestro-detalle, consulta por fechas y exportación
├── ejemplos/                      # Archivos PDF y Excel de muestra generados por el sistema
├── models/
│   ├── auth_models.py             # Autenticación y verificación PBKDF2-HMAC-SHA256
│   ├── crud_models.py             # Repositorios y validaciones de negocio de las 7 tablas
│   ├── database.py                # Conexión MySQL, execute_proc y execute_transaction
│   └── maestro_detalle_models.py  # Lógica transaccional maestro-detalle y cálculo de totales
├── sql/
│   ├── 01_schema.sql              # Creación de base de datos y 7 tablas relacionales
│   ├── 02_seed_data.sql           # Datos iniciales de prueba
│   ├── 03_stored_procedures.sql   # Procedimientos almacenados base
│   ├── 04_procedimientos_mvc.sql  # Procedimientos CRUD completos para los 7 módulos
│   └── 05_producto_mvc.sql        # Tabla usuarios, login, maestro-detalle y consulta por fechas
├── utils/
│   ├── image_helper.py            # Copia y redimensionamiento de imágenes con Pillow
│   └── report_exporter.py         # Generación de comprobantes PDF (fpdf2) y Excel (openpyxl)
├── views/
│   ├── base_view.py               # Vista base con helpers de Treeview, Combobox y mensajes
│   ├── crud_views.py              # Vistas de los 7 módulos CRUD
│   ├── login_view.py              # Ventana de inicio de sesión previa a la aplicación
│   └── maestro_detalle_view.py    # Vista de registro maestro-detalle y consulta por fechas
├── .env.example                   # Plantilla de variables de entorno de conexión
├── .gitignore                     # Exclusión de .env, .venv y archivos temporales
├── config.py                      # Lectura de variables de entorno
├── crear_usuarios_demo.py         # Script de creación de usuarios de prueba con PBKDF2 + sal
├── main_mvc.py                    # Punto de entrada principal de la aplicación
├── MANUAL_USUARIO.md              # Guía de uso paso a paso
├── README.md                      # Documentación del proyecto
└── requirements.txt               # Dependencias de Python