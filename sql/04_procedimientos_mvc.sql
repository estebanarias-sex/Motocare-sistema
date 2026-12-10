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