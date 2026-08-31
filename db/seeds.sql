-- 1. Usuarios Administradores (M3: Seguridad)
-- CORREGIDO: password_hash ahora es un hash bcrypt real, no texto plano
-- admin            -> contraseña real: admin123
-- control_escolar  -> contraseña real: clave2026
INSERT INTO usuarios_admin (usuario, password_hash, rol)
VALUES
('admin', '$2b$12$pqXebBcU.T2k/cg1iNNgjeCO4XtYMJ8/rwsOc.M0m/nn6wPyxI6ke', 'SUPERADMIN'),
('control_escolar', '$2b$12$pnrdZScwNDbi2hW/wWVSQePbJl9UyZJjy6ac.GoLLD6wzmgWVWGlu', 'ADMIN');


-- 2. Estudiantes de Prueba (M1: Estudiantes) 
INSERT INTO estudiantes (id, num_control, nombre, carrera, estatus)
VALUES
(1, '22390101', 'Juan Pablo Martinez Cruz', 'Ing. en Sistemas Computacionales', 'ACTIVO'),
(2, '22390102', 'Maria Fernanda Gomez Rios', 'Ing. en Sistemas Computacionales', 'ACTIVO'),
(3, '22390205', 'Carlos Eduardo Lopez Silva', 'Ing. Mechatronica', 'ACTIVO'),
(4, '21390310', 'Ana Sofia Hernandez Ruiz', 'Ing. Industrial', 'ACTIVO'),
(5, '20390099', 'Roberto Sanchez Peralta', 'Ing. en Sistemas Computacionales', 'INACTIVO');


-- 3. Docentes de Prueba (M1: Docentes)
INSERT INTO docentes (id, RFC, nombre, departamento, estatus)
VALUES
(1, 'DOC-102030', 'Ing. Roberto Gomez Bolaños', 'Sistemas y Computación', 'ACTIVO'),
(2, 'DOC-405060', 'Dra. Patricia Morales Hernandez', 'Ciencias Básicas', 'ACTIVO');


-- 4. Credenciales RFID (M1: Credenciales) -
INSERT INTO credenciales (estudiante_id, uid_tarjeta, tipo_credencial)
VALUES
(1, '33A1C40A', 'ALUMNO'),    -- UID para pruebas en Wokwi
(2, 'A1B2C3D4', 'ALUMNO'),
(3, 'E5F6G7H8', 'ALUMNO'),
(4, '9I0J1K2L', 'ALUMNO');

-- Corregido: docente_id ya existe en el schema, este insert ya no da error
INSERT INTO credenciales (docente_id, uid_tarjeta, tipo_credencial)
VALUES
(1, '99887766', 'DOCENTE'),
(2, '11223344', 'DOCENTE');


-- 5. Historial Simulado (M2: Historial)
INSERT INTO historial_accesos (nombre, hora_entrada)
VALUES
('Juan Pablo Martinez Cruz', '2026-08-26 07:45:12'),
('Ing. Roberto Gomez Bolaños', '2026-08-26 07:50:00'),
('Maria Fernanda Gomez Rios', '2026-08-26 07:52:30'),
('Carlos Eduardo Lopez Silva', '2026-08-26 08:02:18'),
('Dra. Patricia Morales Hernandez', '2026-08-26 08:10:05'),
('Juan Pablo Martinez Cruz', '2026-08-26 13:10:45');