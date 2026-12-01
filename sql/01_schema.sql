DROP DATABASE IF EXISTS motocare_db;
CREATE DATABASE motocare_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE motocare_db;

-- 1. Catálogo de ciudades
CREATE TABLE ciudades (
    id_ciudad INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(80) NOT NULL UNIQUE
);

-- 2. Catálogo de tipos de servicio
CREATE TABLE tipos_servicio (
    id_tipo_servicio INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE,
    precio_base DECIMAL(10, 2) NOT NULL
);

-- 3. Propietarios
CREATE TABLE propietarios (
    id_propietario INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    telefono VARCHAR(20) NOT NULL,
    correo VARCHAR(100) NOT NULL UNIQUE,
    id_ciudad INT NOT NULL,
    FOREIGN KEY (id_ciudad) REFERENCES ciudades(id_ciudad)
);

-- 4. Mecánicos
CREATE TABLE mecanicos (
    id_mecanico INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    especialidad VARCHAR(80) NOT NULL,
    activo BOOLEAN DEFAULT TRUE
);

-- 5. Motocicletas
CREATE TABLE motocicletas (
    id_moto VARCHAR(15) PRIMARY KEY,
    marca VARCHAR(50) NOT NULL,
    modelo VARCHAR(60) NOT NULL,
    cilindraje INT NOT NULL,
    anio INT NOT NULL,
    estado ENUM('Activa', 'En mantenimiento', 'Inactiva') DEFAULT 'Activa',
    garantia_vigente BOOLEAN DEFAULT TRUE,
    garantia_meses INT DEFAULT 12,
    ruta_imagen VARCHAR(255) DEFAULT 'assets/default_moto.png',
    fecha_registro DATE NOT NULL,
    id_propietario INT NOT NULL,
    FOREIGN KEY (id_propietario) REFERENCES propietarios(id_propietario)
);

-- 6. Órdenes de servicio (Maestro)
CREATE TABLE ordenes_servicio (
    id_orden INT AUTO_INCREMENT PRIMARY KEY,
    id_moto VARCHAR(15) NOT NULL,
    id_mecanico INT NOT NULL,
    fecha_orden DATE NOT NULL,
    estado_orden VARCHAR(30) DEFAULT 'Cerrada',
    FOREIGN KEY (id_moto) REFERENCES motocicletas(id_moto) ON DELETE CASCADE,
    FOREIGN KEY (id_mecanico) REFERENCES mecanicos(id_mecanico)
);

-- 7. Detalle de mantenimientos (Detalle)
CREATE TABLE detalle_mantenimientos (
    id_detalle INT AUTO_INCREMENT PRIMARY KEY,
    id_orden INT NOT NULL,
    id_tipo_servicio INT NOT NULL,
    costo DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (id_orden) REFERENCES ordenes_servicio(id_orden) ON DELETE CASCADE,
    FOREIGN KEY (id_tipo_servicio) REFERENCES tipos_servicio(id_tipo_servicio)
);