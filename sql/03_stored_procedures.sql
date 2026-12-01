USE motocare_db;
DELIMITER //

-- Catálogos (requisito: procedimiento de listado)
CREATE PROCEDURE sp_ListarCiudades()
BEGIN
    SELECT id_ciudad, nombre
    FROM ciudades
    ORDER BY nombre;
END //

CREATE PROCEDURE sp_ListarTiposServicio()
BEGIN
    SELECT id_tipo_servicio, nombre, precio_base
    FROM tipos_servicio
    ORDER BY nombre;
END //

-- Motocicletas: Listar, Obtener, Buscar, Insertar, Actualizar, Eliminar
CREATE PROCEDURE sp_ListarMotocicletas()
BEGIN
    SELECT m.*, p.nombre AS propietario_nombre
    FROM motocicletas m
    INNER JOIN propietarios p ON m.id_propietario = p.id_propietario
    ORDER BY m.id_moto;
END //

CREATE PROCEDURE sp_ObtenerMotocicleta(IN p_id_moto VARCHAR(15))
BEGIN
    SELECT m.*, p.nombre AS propietario_nombre
    FROM motocicletas m
    INNER JOIN propietarios p ON m.id_propietario = p.id_propietario
    WHERE m.id_moto = p_id_moto;
END //

CREATE PROCEDURE sp_BuscarMotocicletas(IN p_texto VARCHAR(100))
BEGIN
    SELECT m.*, p.nombre AS propietario_nombre
    FROM motocicletas m
    INNER JOIN propietarios p ON m.id_propietario = p.id_propietario
    WHERE m.id_moto LIKE CONCAT('%', p_texto, '%')
       OR m.marca LIKE CONCAT('%', p_texto, '%')
       OR m.modelo LIKE CONCAT('%', p_texto, '%')
       OR p.nombre LIKE CONCAT('%', p_texto, '%');
END //

CREATE PROCEDURE sp_InsertarMotocicleta(
    IN p_id_moto VARCHAR(15),
    IN p_marca VARCHAR(50),
    IN p_modelo VARCHAR(60),
    IN p_cilindraje INT,
    IN p_anio INT,
    IN p_estado VARCHAR(20),
    IN p_garantia_vigente BOOLEAN,
    IN p_garantia_meses INT,
    IN p_ruta_imagen VARCHAR(255),
    IN p_fecha_registro DATE,
    IN p_id_propietario INT
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;
        IF EXISTS (SELECT 1 FROM motocicletas WHERE id_moto = p_id_moto) THEN
            SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Ya existe una motocicleta con ese ID.';
        END IF;

        INSERT INTO motocicletas (
            id_moto, marca, modelo, cilindraje, anio, estado,
            garantia_vigente, garantia_meses, ruta_imagen, fecha_registro, id_propietario
        ) VALUES (
            p_id_moto, p_marca, p_modelo, p_cilindraje, p_anio, p_estado,
            p_garantia_vigente, p_garantia_meses, p_ruta_imagen, p_fecha_registro, p_id_propietario
        );
    COMMIT;
END //

CREATE PROCEDURE sp_ActualizarMotocicleta(
    IN p_id_moto VARCHAR(15),
    IN p_marca VARCHAR(50),
    IN p_modelo VARCHAR(60),
    IN p_cilindraje INT,
    IN p_anio INT,
    IN p_estado VARCHAR(20),
    IN p_garantia_vigente BOOLEAN,
    IN p_garantia_meses INT,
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
            id_propietario = p_id_propietario
        WHERE id_moto = p_id_moto;
    COMMIT;
END //

CREATE PROCEDURE sp_EliminarMotocicleta(IN p_id_moto VARCHAR(15))
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;
        IF NOT EXISTS (SELECT 1 FROM motocicletas WHERE id_moto = p_id_moto) THEN
            SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'La motocicleta no existe para eliminar.';
        END IF;

        DELETE FROM motocicletas WHERE id_moto = p_id_moto;
    COMMIT;
END //

DELIMITER ;[cite: 1]