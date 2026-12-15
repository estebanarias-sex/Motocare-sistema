USE motocare_db;
DELIMITER //

CREATE TABLE IF NOT EXISTS usuarios (
    id_usuario INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    nombre_completo VARCHAR(100) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    salt VARCHAR(64) NOT NULL,
    rol ENUM('admin', 'operador') NOT NULL DEFAULT 'operador',
    activo BOOLEAN NOT NULL DEFAULT TRUE
) //

CREATE PROCEDURE sp_ObtenerUsuarioPorUsername(IN p_username VARCHAR(50))
BEGIN
    SELECT id_usuario, username, nombre_completo, password_hash, salt, rol, activo
    FROM usuarios
    WHERE username = p_username
    LIMIT 1;
END //

CREATE PROCEDURE sp_ListarUsuarios()
BEGIN
    SELECT id_usuario, username, nombre_completo, rol, activo
    FROM usuarios
    ORDER BY id_usuario;
END //

CREATE PROCEDURE sp_InsertarOrdenEncabezado(
    IN p_id_moto VARCHAR(15),
    IN p_id_mecanico INT,
    IN p_fecha_orden DATE,
    IN p_estado_orden VARCHAR(30)
)
BEGIN
    IF NOT EXISTS (SELECT 1 FROM motocicletas WHERE id_moto = p_id_moto) THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'La motocicleta seleccionada no existe.';
    END IF;

    IF NOT EXISTS (SELECT 1 FROM mecanicos WHERE id_mecanico = p_id_mecanico AND activo = TRUE) THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'El mecánico seleccionado no existe o está inactivo.';
    END IF;

    INSERT INTO ordenes_servicio (id_moto, id_mecanico, fecha_orden, estado_orden)
    VALUES (p_id_moto, p_id_mecanico, p_fecha_orden, p_estado_orden);

    SELECT LAST_INSERT_ID() AS id_orden;
END //

CREATE PROCEDURE sp_MarcarMotoEnMantenimiento(IN p_id_moto VARCHAR(15))
BEGIN
    UPDATE motocicletas
    SET estado = 'En mantenimiento'
    WHERE id_moto = p_id_moto;
END //

CREATE PROCEDURE sp_ConsultarOrdenesPorFecha(
    IN p_fecha_inicio DATE,
    IN p_fecha_fin DATE
)
BEGIN
    SELECT
        o.id_orden,
        o.fecha_orden,
        o.estado_orden,
        o.id_moto,
        m.marca,
        m.modelo,
        p.nombre AS propietario_nombre,
        mc.nombre AS mecanico_nombre,
        COALESCE(SUM(d.costo), 0.00) AS total_orden
    FROM ordenes_servicio o
    INNER JOIN motocicletas m ON o.id_moto = m.id_moto
    INNER JOIN propietarios p ON m.id_propietario = p.id_propietario
    INNER JOIN mecanicos mc ON o.id_mecanico = mc.id_mecanico
    LEFT JOIN detalle_mantenimientos d ON o.id_orden = d.id_orden
    WHERE o.fecha_orden BETWEEN p_fecha_inicio AND p_fecha_fin
    GROUP BY o.id_orden, o.fecha_orden, o.estado_orden, o.id_moto, m.marca, m.modelo, p.nombre, mc.nombre
    ORDER BY o.fecha_orden DESC, o.id_orden DESC;
END //

CREATE PROCEDURE sp_ObtenerDetallePorOrden(IN p_id_orden INT)
BEGIN
    SELECT
        d.id_detalle,
        d.id_orden,
        d.id_tipo_servicio,
        t.nombre AS servicio_nombre,
        t.precio_base,
        d.costo AS subtotal
    FROM detalle_mantenimientos d
    INNER JOIN tipos_servicio t ON d.id_tipo_servicio = t.id_tipo_servicio
    WHERE d.id_orden = p_id_orden
    ORDER BY d.id_detalle;
END //

DELIMITER ;