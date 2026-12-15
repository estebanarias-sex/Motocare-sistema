USE motocare_db;
DELIMITER //

DROP PROCEDURE IF EXISTS sp_ActualizarMotocicleta //
CREATE PROCEDURE sp_ActualizarMotocicleta(
    IN p_id_moto VARCHAR(15),
    IN p_marca VARCHAR(50),
    IN p_modelo VARCHAR(60),
    IN p_cilindraje INT,
    IN p_anio INT,
    IN p_estado VARCHAR(20),
    IN p_garantia_vigente BOOLEAN,
    IN p_garantia_meses INT,
    IN p_ruta_imagen VARCHAR(255),
    IN p_id_propietario INT
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;
        IF NOT EXISTS (SELECT 1 FROM motocicletas WHERE id_moto = p_id_moto) THEN
            SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'La motocicleta no existe para actualizar.';
        END IF;

        UPDATE motocicletas
        SET marca = p_marca,
            modelo = p_modelo,
            cilindraje = p_cilindraje,
            anio = p_anio,
            estado = p_estado,
            garantia_vigente = p_garantia_vigente,
            garantia_meses = p_garantia_meses,
            ruta_imagen = p_ruta_imagen,
            id_propietario = p_id_propietario
        WHERE id_moto = p_id_moto;
    COMMIT;
END //

CREATE PROCEDURE sp_ListarPropietarios()
BEGIN
    SELECT p.id_propietario, p.nombre, p.telefono, p.correo, p.id_ciudad, c.nombre AS ciudad_nombre
    FROM propietarios p
    INNER JOIN ciudades c ON p.id_ciudad = c.id_ciudad
    ORDER BY p.id_propietario;
END //

CREATE PROCEDURE sp_BuscarPropietarios(IN p_texto VARCHAR(100))
BEGIN
    SELECT p.id_propietario, p.nombre, p.telefono, p.correo, p.id_ciudad, c.nombre AS ciudad_nombre
    FROM propietarios p
    INNER JOIN ciudades c ON p.id_ciudad = c.id_ciudad
    WHERE p.nombre LIKE CONCAT('%', p_texto, '%')
       OR p.correo LIKE CONCAT('%', p_texto, '%')
       OR p.telefono LIKE CONCAT('%', p_texto, '%')
       OR c.nombre LIKE CONCAT('%', p_texto, '%');
END //

CREATE PROCEDURE sp_InsertarPropietario(
    IN p_nombre VARCHAR(100),
    IN p_telefono VARCHAR(20),
    IN p_correo VARCHAR(100),
    IN p_id_ciudad INT
)
BEGIN
    INSERT INTO propietarios (nombre, telefono, correo, id_ciudad)
    VALUES (p_nombre, p_telefono, p_correo, p_id_ciudad);
END //

CREATE PROCEDURE sp_ActualizarPropietario(
    IN p_id_propietario INT,
    IN p_nombre VARCHAR(100),
    IN p_telefono VARCHAR(20),
    IN p_correo VARCHAR(100),
    IN p_id_ciudad INT
)
BEGIN
    UPDATE propietarios
    SET nombre = p_nombre,
        telefono = p_telefono,
        correo = p_correo,
        id_ciudad = p_id_ciudad
    WHERE id_propietario = p_id_propietario;
END //

CREATE PROCEDURE sp_EliminarPropietario(IN p_id_propietario INT)
BEGIN
    DELETE FROM propietarios WHERE id_propietario = p_id_propietario;
END //

CREATE PROCEDURE sp_ListarMecanicos()
BEGIN
    SELECT id_mecanico, nombre, especialidad, activo
    FROM mecanicos
    ORDER BY nombre;
END //

CREATE PROCEDURE sp_ListarOrdenesServicio()
BEGIN
    SELECT o.id_orden, o.id_moto, m.marca, m.modelo, o.id_mecanico, mc.nombre AS mecanico_nombre,
           o.fecha_orden, o.estado_orden
    FROM ordenes_servicio o
    INNER JOIN motocicletas m ON o.id_moto = m.id_moto
    INNER JOIN mecanicos mc ON o.id_mecanico = mc.id_mecanico
    ORDER BY o.id_orden DESC;
END //

CREATE PROCEDURE sp_BuscarOrdenesServicio(IN p_texto VARCHAR(100))
BEGIN
    SELECT o.id_orden, o.id_moto, m.marca, m.modelo, o.id_mecanico, mc.nombre AS mecanico_nombre,
           o.fecha_orden, o.estado_orden
    FROM ordenes_servicio o
    INNER JOIN motocicletas m ON o.id_moto = m.id_moto
    INNER JOIN mecanicos mc ON o.id_mecanico = mc.id_mecanico
    WHERE o.id_moto LIKE CONCAT('%', p_texto, '%')
       OR m.marca LIKE CONCAT('%', p_texto, '%')
       OR mc.nombre LIKE CONCAT('%', p_texto, '%')
       OR o.estado_orden LIKE CONCAT('%', p_texto, '%');
END //

CREATE PROCEDURE sp_InsertarOrdenServicio(
    IN p_id_moto VARCHAR(15),
    IN p_id_mecanico INT,
    IN p_fecha_orden DATE,
    IN p_estado_orden VARCHAR(30)
)
BEGIN
    INSERT INTO ordenes_servicio (id_moto, id_mecanico, fecha_orden, estado_orden)
    VALUES (p_id_moto, p_id_mecanico, p_fecha_orden, p_estado_orden);
END //

CREATE PROCEDURE sp_ActualizarOrdenServicio(
    IN p_id_orden INT,
    IN p_id_moto VARCHAR(15),
    IN p_id_mecanico INT,
    IN p_fecha_orden DATE,
    IN p_estado_orden VARCHAR(30)
)
BEGIN
    UPDATE ordenes_servicio
    SET id_moto = p_id_moto,
        id_mecanico = p_id_mecanico,
        fecha_orden = p_fecha_orden,
        estado_orden = p_estado_orden
    WHERE id_orden = p_id_orden;
END //

CREATE PROCEDURE sp_EliminarOrdenServicio(IN p_id_orden INT)
BEGIN
    DELETE FROM ordenes_servicio WHERE id_orden = p_id_orden;
END //

DELIMITER ;

USE motocare_db;
DELIMITER //

-- Ciudades
CREATE PROCEDURE sp_BuscarCiudades(IN p_texto VARCHAR(80))
BEGIN
    SELECT id_ciudad, nombre
    FROM ciudades
    WHERE nombre LIKE CONCAT('%', p_texto, '%')
    ORDER BY nombre;
END //

CREATE PROCEDURE sp_InsertarCiudad(IN p_nombre VARCHAR(80))
BEGIN
    INSERT INTO ciudades (nombre) VALUES (p_nombre);
END //

CREATE PROCEDURE sp_ActualizarCiudad(IN p_id_ciudad INT, IN p_nombre VARCHAR(80))
BEGIN
    UPDATE ciudades SET nombre = p_nombre WHERE id_ciudad = p_id_ciudad;
END //

CREATE PROCEDURE sp_EliminarCiudad(IN p_id_ciudad INT)
BEGIN
    DELETE FROM ciudades WHERE id_ciudad = p_id_ciudad;
END //

-- Mecánicos
CREATE PROCEDURE sp_BuscarMecanicos(IN p_texto VARCHAR(100))
BEGIN
    SELECT id_mecanico, nombre, especialidad, activo
    FROM mecanicos
    WHERE nombre LIKE CONCAT('%', p_texto, '%')
       OR especialidad LIKE CONCAT('%', p_texto, '%')
    ORDER BY id_mecanico;
END //

CREATE PROCEDURE sp_InsertarMecanico(
    IN p_nombre VARCHAR(100),
    IN p_especialidad VARCHAR(80),
    IN p_activo BOOLEAN
)
BEGIN
    INSERT INTO mecanicos (nombre, especialidad, activo)
    VALUES (p_nombre, p_especialidad, p_activo);
END //

CREATE PROCEDURE sp_ActualizarMecanico(
    IN p_id_mecanico INT,
    IN p_nombre VARCHAR(100),
    IN p_especialidad VARCHAR(80),
    IN p_activo BOOLEAN
)
BEGIN
    UPDATE mecanicos
    SET nombre = p_nombre,
        especialidad = p_especialidad,
        activo = p_activo
    WHERE id_mecanico = p_id_mecanico;
END //

CREATE PROCEDURE sp_EliminarMecanico(IN p_id_mecanico INT)
BEGIN
    DELETE FROM mecanicos WHERE id_mecanico = p_id_mecanico;
END //

-- Tipos de servicio
CREATE PROCEDURE sp_BuscarTiposServicio(IN p_texto VARCHAR(100))
BEGIN
    SELECT id_tipo_servicio, nombre, precio_base
    FROM tipos_servicio
    WHERE nombre LIKE CONCAT('%', p_texto, '%')
    ORDER BY id_tipo_servicio;
END //

CREATE PROCEDURE sp_InsertarTipoServicio(
    IN p_nombre VARCHAR(100),
    IN p_precio_base DECIMAL(10, 2)
)
BEGIN
    INSERT INTO tipos_servicio (nombre, precio_base)
    VALUES (p_nombre, p_precio_base);
END //

CREATE PROCEDURE sp_ActualizarTipoServicio(
    IN p_id_tipo_servicio INT,
    IN p_nombre VARCHAR(100),
    IN p_precio_base DECIMAL(10, 2)
)
BEGIN
    UPDATE tipos_servicio
    SET nombre = p_nombre,
        precio_base = p_precio_base
    WHERE id_tipo_servicio = p_id_tipo_servicio;
END //

CREATE PROCEDURE sp_EliminarTipoServicio(IN p_id_tipo_servicio INT)
BEGIN
    DELETE FROM tipos_servicio WHERE id_tipo_servicio = p_id_tipo_servicio;
END //

-- Detalle de mantenimientos
CREATE PROCEDURE sp_ListarDetalleMantenimientos()
BEGIN
    SELECT d.id_detalle, d.id_orden, o.id_moto, d.id_tipo_servicio,
           t.nombre AS tipo_servicio_nombre, d.costo
    FROM detalle_mantenimientos d
    INNER JOIN ordenes_servicio o ON d.id_orden = o.id_orden
    INNER JOIN tipos_servicio t ON d.id_tipo_servicio = t.id_tipo_servicio
    ORDER BY d.id_detalle DESC;
END //

CREATE PROCEDURE sp_BuscarDetalleMantenimientos(IN p_texto VARCHAR(100))
BEGIN
    SELECT d.id_detalle, d.id_orden, o.id_moto, d.id_tipo_servicio,
           t.nombre AS tipo_servicio_nombre, d.costo
    FROM detalle_mantenimientos d
    INNER JOIN ordenes_servicio o ON d.id_orden = o.id_orden
    INNER JOIN tipos_servicio t ON d.id_tipo_servicio = t.id_tipo_servicio
    WHERE CAST(d.id_orden AS CHAR) LIKE CONCAT('%', p_texto, '%')
       OR o.id_moto LIKE CONCAT('%', p_texto, '%')
       OR t.nombre LIKE CONCAT('%', p_texto, '%');
END //

CREATE PROCEDURE sp_InsertarDetalleMantenimiento(
    IN p_id_orden INT,
    IN p_id_tipo_servicio INT,
    IN p_costo DECIMAL(10, 2)
)
BEGIN
    INSERT INTO detalle_mantenimientos (id_orden, id_tipo_servicio, costo)
    VALUES (p_id_orden, p_id_tipo_servicio, p_costo);
END //

CREATE PROCEDURE sp_ActualizarDetalleMantenimiento(
    IN p_id_detalle INT,
    IN p_id_orden INT,
    IN p_id_tipo_servicio INT,
    IN p_costo DECIMAL(10, 2)
)
BEGIN
    UPDATE detalle_mantenimientos
    SET id_orden = p_id_orden,
        id_tipo_servicio = p_id_tipo_servicio,
        costo = p_costo
    WHERE id_detalle = p_id_detalle;
END //

CREATE PROCEDURE sp_EliminarDetalleMantenimiento(IN p_id_detalle INT)
BEGIN
    DELETE FROM detalle_mantenimientos WHERE id_detalle = p_id_detalle;
END //

DELIMITER ;