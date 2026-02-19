-- INNTECH - SCRIPT DE INSERCIÓN DE DATOS

INSERT INTO rol (
    nombre, 
    descripcion, 
    date_created,
    date_updated
) VALUES
('Administrador', 'Rol con todos los permisos del sistema.', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Limpiador', 'Rol encargado de gestionar la limpieza de las habitaciones.', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Cliente', 'Rol para los usuarios que realizan reservas y usan los servicios del hotel.', '2026-01-01 00:00:00', '2026-01-01 00:00:00');

INSERT INTO modulo (
    nombre, ruta, 
    descripcion, 
    date_created,
    date_updated
) VALUES
('Reservar', '/reservar', NULL, '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Historial Reservas', '/historial_reservas', NULL, '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Notificar', '/notificar', NULL, '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Limpieza Habitaciones', '/limpieza_habitaciones', NULL, '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Notificaciones', '/notificaciones', NULL, '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Getionar Usuarios', '/gestionar_usuarios', NULL, '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Gestionar Roles', '/gestionar_roles', NULL, '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Gestionar Documentos', '/gestionar_documentos', NULL, '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Gestionar Habitaciones', '/gestionar_habitaciones', NULL, '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Gestionar Reservas', '/gestionar_reservas', NULL, '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Check IN', '/check_in', NULL, '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Check OUT', '/check_out', NULL, '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Estadisticas', '/estadisticas', NULL, '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Informacion Turistica', '/informacion_turitica', NULL, '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Gestionar IT', '/gestionar_it', NULL, '2026-01-01 00:00:00', '2026-01-01 00:00:00');

INSERT INTO tipo_documento (
    nombre, 
    descripcion, 
    date_created,
    date_updated
) VALUES
('Cédula de Ciudadanía', 'Documento de identificación para ciudadanos colombianos mayores de 18 años.', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Tarjeta de Identidad', 'Documento de identificación para menores de edad entre 7 y 17 años.', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Registro Civil', 'Documento que acredita el nacimiento de una persona.', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Cédula de Extranjería', 'Documento de identificación para extranjeros residentes en Colombia.', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Pasaporte', 'Documento internacional de viaje emitido por el país de origen.', '2026-01-01 00:00:00', '2026-01-01 00:00:00');

INSERT INTO tipo_habitacion (
    nombre, 
    descripcion, 
    capacidad_max, 
    precio_x_dia, 
    date_created,
    date_updated
) VALUES
('Habitación Sencilla', NULL, 1, 40000.00, '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Habitación Doble', NULL, 2, 60000.00, '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Habitación Múltiple', NULL, 3, 80000.00, '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Habitación Quintuple', NULL, 5, 100000.00, '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
('Habitación Sextuple', NULL, 6, 120000.00, '2026-01-01 00:00:00', '2026-01-01 00:00:00');

INSERT INTO habitacion (
    id_thabitacion, 
    numero, 
    date_created,
    date_updated
) VALUES
-- Piso 2
(1, '201', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
(1, '202', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
(1, '203', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
(2, '204', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
(2, '205', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),

-- Piso 3
(1, '301', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
(1, '302', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
(2, '303', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
(2, '304', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
(2, '305', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),

-- Piso 4
(3, '401', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
(3, '402', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
(3, '403', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
(3, '404', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
(3, '405', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),

-- Piso 5
(4, '501', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
(4, '502', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
(4, '503', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
(5, '504', '2026-01-01 00:00:00', '2026-01-01 00:00:00'),
(5, '505', '2026-01-01 00:00:00', '2026-01-01 00:00:00');