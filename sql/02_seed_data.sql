USE motocare_db;

-- 1. Ciudades (5 registros)
INSERT INTO ciudades (nombre) VALUES
('Medellin'),
('Envigado'),
('Sabaneta'),
('Itagui'),
('Bello');

-- 2. Tipos de servicio (5 registros)
INSERT INTO tipos_servicio (nombre, precio_base) VALUES
('Cambio de aceite', 85000.00),
('Revision de frenos', 120000.00),
('Cambio de filtros', 70000.00),
('Revision general', 180000.00),
('Sincronizacion', 110000.00);

-- 3. Propietarios (12 registros)
INSERT INTO propietarios (nombre, telefono, correo, id_ciudad) VALUES
('Carlos Perez', '3001112233', 'carlos@email.com', 1),
('Laura Gomez', '3002223344', 'laura@email.com', 2),
('Andres Torres', '3003334455', 'andres@email.com', 1),
('Daniel Restrepo', '3004445566', 'daniel@email.com', 3),
('Santiago Ruiz', '3005556677', 'santiago@email.com', 2),
('Julian Marquez', '3006667788', 'julian@email.com', 1),
('Miguel Angel Diaz', '3007778899', 'miguel@email.com', 3),
('Felipe Cardona', '3008889900', 'felipe@email.com', 1),
('Andres Mejia', '3009990011', 'andresm@email.com', 2),
('David Castano', '3010001122', 'david@email.com', 3),
('Juan David Lopez', '3011112233', 'juandavid@email.com', 1),
('Sebastian Arango', '3012223344', 'sebastian@email.com', 2);

-- 4. Mecánicos (10 registros)
INSERT INTO mecanicos (nombre, especialidad, activo) VALUES
('Jorge Zapata', 'Motor y transmision', TRUE),
('Camilo Velez', 'Frenos y suspension', TRUE),
('Mateo Osorio', 'Inyeccion electronica', TRUE),
('Cristian Hoyos', 'Mantenimiento general', TRUE),
('Esteban Rios', 'Alta cilindrada', TRUE),
('Valentina Toro', 'Electricidad y bateria', TRUE),
('Samuel Montoya', 'Llantas y alineacion', TRUE),
('Nicolas Giraldo', 'Motor y transmision', TRUE),
('Tomas Palacio', 'Frenos y suspension', TRUE),
('Alejandro Cano', 'Mantenimiento general', FALSE);

-- 5. Motocicletas (12 registros)
INSERT INTO motocicletas (id_moto, marca, modelo, cilindraje, anio, estado, garantia_vigente, garantia_meses, ruta_imagen, fecha_registro, id_propietario) VALUES
('MOTO001', 'Yamaha', 'MT-03', 321, 2024, 'Activa', TRUE, 24, 'img/mt03.jpg', '2026-01-10', 1),
('MOTO002', 'Honda', 'CB190R', 184, 2023, 'Activa', TRUE, 12, 'img/cb190r.jpg', '2026-01-15', 2),
('MOTO003', 'Suzuki', 'Gixxer 250', 249, 2025, 'En mantenimiento', TRUE, 24, 'img/gixxer250.jpg', '2026-02-02', 3),
('MOTO004', 'Bajaj', 'Dominar 400', 373, 2024, 'Activa', TRUE, 24, 'img/dominar400.jpg', '2026-02-10', 4),
('MOTO005', 'KTM', 'Duke 200', 199, 2023, 'Activa', FALSE, 12, 'img/duke200.jpg', '2026-03-01', 5),
('MOTO006', 'Kawasaki', 'Ninja 400', 399, 2025, 'Activa', TRUE, 36, 'img/ninja400.jpg', '2026-03-15', 6),
('MOTO007', 'Yamaha', 'FZ25', 249, 2022, 'Inactiva', FALSE, 0, 'img/fz25.jpg', '2026-04-01', 7),
('MOTO008', 'Honda', 'XR190L', 184, 2024, 'En mantenimiento', TRUE, 12, 'img/xr190l.jpg', '2026-04-12', 8),
('MOTO009', 'BMW', 'G310R', 313, 2025, 'Activa', TRUE, 24, 'img/g310r.jpg', '2026-05-01', 9),
('MOTO010', 'TVS', 'Apache RTR 200', 197, 2023, 'Activa', FALSE, 0, 'img/apache200.jpg', '2026-05-15', 10),
('MOTO011', 'Hero', 'Xpulse 200', 199, 2024, 'Activa', TRUE, 18, 'img/xpulse200.jpg', '2026-06-01', 11),
('MOTO012', 'Kawasaki', 'Versys 650', 649, 2025, 'Activa', TRUE, 36, 'img/versys650.jpg', '2026-07-15', 12);

-- 6. Órdenes de servicio - Maestro (12 registros)
INSERT INTO ordenes_servicio (id_moto, id_mecanico, fecha_orden, estado_orden) VALUES
('MOTO001', 1, '2026-07-10', 'Cerrada'),
('MOTO002', 2, '2026-07-12', 'Cerrada'),
('MOTO003', 3, '2026-08-01', 'En proceso'),
('MOTO004', 4, '2026-07-18', 'Cerrada'),
('MOTO005', 5, '2026-08-05', 'Cerrada'),
('MOTO006', 1, '2026-08-10', 'Cerrada'),
('MOTO007', 2, '2026-07-25', 'Cerrada'),
('MOTO008', 3, '2026-08-15', 'En proceso'),
('MOTO009', 4, '2026-08-18', 'Cerrada'),
('MOTO010', 5, '2026-08-22', 'Cerrada'),
('MOTO011', 1, '2026-09-01', 'Cerrada'),
('MOTO012', 2, '2026-09-10', 'Cerrada');

-- 7. Detalle de mantenimientos - Detalle (14 registros)
INSERT INTO detalle_mantenimientos (id_orden, id_tipo_servicio, costo) VALUES
(1, 1, 85000.00),
(1, 2, 120000.00),
(2, 1, 75000.00),
(2, 3, 65000.00),
(3, 2, 150000.00),
(3, 1, 90000.00),
(4, 3, 70000.00),
(4, 4, 180000.00),
(5, 1, 95000.00),
(5, 2, 130000.00),
(6, 1, 110000.00),
(6, 4, 200000.00),
(7, 2, 115000.00),
(8, 5, 110000.00);