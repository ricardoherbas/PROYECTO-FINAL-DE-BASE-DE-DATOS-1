-- creacion de la base de datos
DROP DATABASE IF EXISTS HOSPITAL;
CREATE DATABASE HOSPITAL;
USE HOSPITAL;

-- creacion de tablas
CREATE TABLE Paciente (
  id_paciente INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(100) NOT NULL,
  apellido VARCHAR(100) NOT NULL,
  dni VARCHAR(100) NOT NULL UNIQUE,
  fecha_nacimiento DATE NOT NULL,
  telefono VARCHAR(100),
  direccion VARCHAR(200)
);
CREATE TABLE Especialidad (
  id_especialidad INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(100) NOT NULL UNIQUE
);
CREATE TABLE Medico (
  id_medico INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(100) NOT NULL,
  apellido VARCHAR(100) NOT NULL,
  dni VARCHAR(100) NOT NULL UNIQUE,
  matricula VARCHAR(100) NOT NULL UNIQUE,
  telefono VARCHAR(100),
  id_especialidad INT,
  FOREIGN KEY (id_especialidad) REFERENCES Especialidad(id_especialidad)
);
CREATE TABLE Horario (
	id_horario INT AUTO_INCREMENT PRIMARY KEY,
    hora TIME NOT NULL
);
CREATE TABLE Turno (
  id_turno INT AUTO_INCREMENT PRIMARY KEY,
  id_horario INT,
  id_paciente INT,
  id_medico INT NOT NULL,
  fecha DATE NOT NULL,
  estado ENUM('PROGRAMADO','CANCELADO','REALIZADO') NOT NULL DEFAULT 'PROGRAMADO',
  motivo VARCHAR(200),
  FOREIGN KEY (id_paciente) REFERENCES Paciente(id_paciente)
    ON UPDATE CASCADE
    ON DELETE RESTRICT,
  FOREIGN KEY (id_medico) REFERENCES Medico(id_medico)
    ON UPDATE CASCADE
    ON DELETE RESTRICT,
  FOREIGN KEY (id_horario) REFERENCES Horario(id_horario)
);

-- creacion de indices
CREATE INDEX idx_turno_medico_fecha ON Turno(id_medico, fecha);
CREATE INDEX idx_turno_paciente_fecha ON Turno(id_paciente, fecha);

-- procedimientos para ingresos
DELIMITER $$
	CREATE PROCEDURE IngresarPaciente(IN nuevo_nombre VARCHAR(100),IN nuevo_apellido VARCHAR(100),IN nuevo_dni VARCHAR(100),IN nueva_fecha_nacimiento DATE,IN nuevo_telefono VARCHAR(100),IN  nueva_direccion VARCHAR(200))
BEGIN
	IF EXISTS (SELECT 1 FROM Medico WHERE dni=nuevo_dni) THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='error dni ya existente';
	END IF ;
    IF EXISTS (SELECT 1 FROM Paciente WHERE dni=nuevo_dni) THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='error dni ya existente';
	END IF ;
	INSERT INTO Paciente(nombre,apellido,dni,fecha_nacimiento,telefono,direccion)
    VALUES(nuevo_nombre,nuevo_apellido,nuevo_dni,nueva_fecha_nacimiento,nuevo_telefono,nueva_direccion);
END $$
DELIMITER ;

DELIMITER $$
	CREATE PROCEDURE IngresarMedico(IN nuevo_nombre VARCHAR(100),IN nuevo_apellido VARCHAR(100),IN nuevo_dni VARCHAR(100),IN nueva_matricula VARCHAR(100),IN nuevo_telefono VARCHAR(100),IN  nuevo_id_especialidad INT)
BEGIN
	IF EXISTS (SELECT 1 FROM Medico WHERE dni=nuevo_dni) THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='error dni ya existente';
	END IF ;
    IF EXISTS (SELECT 1 FROM Paciente WHERE dni=nuevo_dni) THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='error dni ya existente';
	END IF ;
	IF NOT EXISTS (SELECT 1 FROM Especialidad WHERE id_especialidad=nuevo_id_especialidad) THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='id_especialidad invalido';
	END IF ;
	INSERT INTO Medico(nombre,apellido,dni,matricula,telefono,id_especialidad)
    VALUES(nuevo_nombre,nuevo_apellido,nuevo_dni,nueva_matricula,nuevo_telefono,nuevo_id_especialidad);
END $$
DELIMITER ;

DELIMITER $$
	CREATE PROCEDURE IngresarEspecialidad(IN nuevo_nombre VARCHAR(100))
BEGIN
	INSERT INTO Especialidad(nombre)
    VALUES(nuevo_nombre);
END $$
DELIMITER ;

DELIMITER $$
	CREATE PROCEDURE IngresarHorario(IN nueva_hora TIME)
BEGIN
	IF nueva_hora<curtime() THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='nueva_hora invalida';
	END IF ;
	INSERT INTO Horario(hora)
    VALUES(nueva_hora);
END $$
DELIMITER ;

DELIMITER $$
	CREATE PROCEDURE IngresarTurno(IN nuevo_id_horario INT,IN nuevo_id_paciente INT,IN nuevo_id_medico INT,nueva_fecha DATE,IN nuevo_estado VARCHAR(100),IN nuevo_motivo VARCHAR(200))
BEGIN
	IF NOT EXISTS (SELECT 1 FROM Horario WHERE id_horario=nuevo_id_horario) THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='id_horario incorrecto';
	END IF ;
    IF NOT EXISTS (SELECT 1 FROM Paciente WHERE id_paciente=nuevo_id_paciente) THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='id_paciente incorrecto';
	END IF ;
    IF NOT EXISTS (SELECT 1 FROM Medico WHERE id_medico=nuevo_id_medico) THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='id_medico incorrecto';
	END IF ;
    IF nueva_fecha<curdate() THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='fecha invalida';
	END IF ;
    IF nuevo_estado NOT IN ('PROGRAMADO','CANCELADO','REALIZADO') THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='estado invalido';
	END IF ;
	INSERT INTO Turno(id_horario,id_paciente,id_medico,fecha,estado,motivo)
    VALUES(nuevo_id_horario,nuevo_id_paciente,nuevo_id_medico,nueva_fecha,nuevo_estado,nuevo_motivo);
END $$
DELIMITER ;

-- procedimientos para vista
DELIMITER $$
	CREATE PROCEDURE Ver_Especialidad()
BEGIN
	SELECT *
    FROM Especialidad;
END $$
DELIMITER ;

DELIMITER $$
	CREATE PROCEDURE Ver_Horario()
BEGIN
	SELECT *
    FROM Horario;
END $$
DELIMITER ;

DELIMITER $$
	CREATE PROCEDURE Ver_Medico()
BEGIN
	SELECT *
    FROM Medico;
END $$
DELIMITER ;

DELIMITER $$
	CREATE PROCEDURE Ver_Paciente()
BEGIN
	SELECT *
    FROM Paciente;
END $$
DELIMITER ;

DELIMITER $$
	CREATE PROCEDURE Ver_Turno()
BEGIN
	SELECT *
    FROM Turno;
END $$
DELIMITER ;

DELIMITER $$
	CREATE PROCEDURE Ver_Turno_Del_Medico_Completo(IN nuevo_id_medico INT)
BEGIN
	IF NOT EXISTS (SELECT 1 FROM Medico WHERE id_medico=nuevo_id_medico) THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='id_medico invalido';
	END IF ;
	SELECT t.id_turno,h.id_horario,p.id_paciente,m.id_medico, t.fecha, t.estado, t.motivo,h.hora,
       p.nombre AS paciente_nombre, p.apellido AS paciente_apellido,
       m.nombre AS medico_nombre, m.apellido AS medico_apellido
	FROM Turno t
	JOIN Horario h ON t.id_horario = h.id_horario
	JOIN Paciente p ON t.id_paciente = p.id_paciente
	JOIN Medico m ON t.id_medico = m.id_medico
	WHERE t.id_medico = nuevo_id_medico;
END $$
DELIMITER ;

DELIMITER $$
	CREATE PROCEDURE Ver_Turno_Del_Medico_Por_Fecha(IN nuevo_id_medico INT,IN nueva_fecha DATE)
BEGIN
	IF NOT EXISTS (SELECT 1 FROM Medico WHERE id_medico=nuevo_id_medico) THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='id_medico invalido';
	END IF ;
	SELECT t.id_turno,h.id_horario,p.id_paciente,m.id_medico, t.fecha, t.estado, t.motivo,h.hora,
       p.nombre AS paciente_nombre, p.apellido AS paciente_apellido,
       m.nombre AS medico_nombre, m.apellido AS medico_apellido
	FROM Turno t
	JOIN Horario h ON t.id_horario = h.id_horario
	JOIN Paciente p ON t.id_paciente = p.id_paciente
	JOIN Medico m ON t.id_medico = m.id_medico
	WHERE t.id_medico = nuevo_id_medico and fecha=nueva_fecha;
END $$
DELIMITER ;

DELIMITER $$
	CREATE PROCEDURE Ver_Turno_Del_Paciente_Completo(IN nuevo_id_paciente INT)
BEGIN
	IF NOT EXISTS (SELECT 1 FROM Paciente WHERE id_paciente=nuevo_id_paciente) THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='id_paciente invalido';
	END IF ;
	SELECT t.id_turno,h.id_horario,p.id_paciente,m.id_medico, t.fecha, t.estado, t.motivo,h.hora,
       p.nombre AS paciente_nombre, p.apellido AS paciente_apellido,
       m.nombre AS medico_nombre, m.apellido AS medico_apellido
	FROM Turno t
	JOIN Horario h ON t.id_horario = h.id_horario
	JOIN Paciente p ON t.id_paciente = p.id_paciente
	JOIN Medico m ON t.id_medico = m.id_medico
	WHERE t.id_paciente = nuevo_id_paciente;
END $$
DELIMITER ;

DELIMITER $$
	CREATE PROCEDURE Ver_Turno_Del_Paciente_Por_Fecha(IN nuevo_id_paciente INT,IN nueva_fecha DATE)
BEGIN
	IF NOT EXISTS (SELECT 1 FROM Paciente WHERE id_paciente=nuevo_id_paciente) THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='id_paciente invalido';
	END IF ;
	SELECT t.id_turno,h.id_horario,p.id_paciente,m.id_medico, t.fecha, t.estado, t.motivo,h.hora,
       p.nombre AS paciente_nombre, p.apellido AS paciente_apellido,
       m.nombre AS medico_nombre, m.apellido AS medico_apellido
	FROM Turno t
	JOIN Horario h ON t.id_horario = h.id_horario
	JOIN Paciente p ON t.id_paciente = p.id_paciente
	JOIN Medico m ON t.id_medico = m.id_medico
	WHERE t.id_paciente = nuevo_id_paciente and fecha=nueva_fecha;
END $$
DELIMITER ;

-- procedimientos para eliminar
DELIMITER $$
	CREATE PROCEDURE EliminarEspecialidad(IN id INT)
BEGIN
	IF NOT EXISTS (SELECT 1 FROM Especialidad WHERE id_especialidad=id) THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='id_especialidad invalido';
	END IF ;
    DELETE 
    FROM Especialidad
    WHERE id_especialidad=id;
END $$
DELIMITER ;

DELIMITER $$
	CREATE PROCEDURE EliminarHorario(IN id INT)
BEGIN
	IF NOT EXISTS (SELECT 1 FROM Horario WHERE id_horario=id) THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='id_horario invalido';
	END IF ;
    DELETE 
    FROM Horario
    WHERE id_horario=id;
END $$
DELIMITER ;

DELIMITER $$
	CREATE PROCEDURE EliminarMedico(IN id INT)
BEGIN
	IF NOT EXISTS (SELECT 1 FROM Medico WHERE id_medico=id) THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='id_medico invalido';
	END IF ;
    DELETE 
    FROM Medico
    WHERE id_medico=id;
END $$
DELIMITER ;

DELIMITER $$
	CREATE PROCEDURE EliminarPaciente(IN id INT)
BEGIN
	IF NOT EXISTS (SELECT 1 FROM Paciente WHERE id_paciente=id) THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='id_paciente invalido';
	END IF ;
    DELETE 
    FROM Paciente
    WHERE id_paciente=id;
END $$
DELIMITER ;

DELIMITER $$
	CREATE PROCEDURE EliminarTurno(IN id INT)
BEGIN
	IF NOT EXISTS (SELECT 1 FROM Turno WHERE id_turno=id) THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='id_turno invalido';
	END IF ;
    DELETE 
    FROM Turno
    WHERE id_turno=id;
END $$
DELIMITER ;

-- procedimiento para cancelar
DELIMITER $$
	CREATE PROCEDURE CancelarTurno(IN id INT)
BEGIN
	IF NOT EXISTS (SELECT 1 FROM Turno WHERE id_turno=id) THEN
		SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT='id_turno invalido';
	END IF ;
    UPDATE Turno 
    SET estado='CANCELADO'
    WHERE id_turno=id;
END $$
DELIMITER ;

-- procedimientos para actualizar
DELIMITER $$
CREATE PROCEDURE ActualizarPaciente(
    IN p_id_paciente INT,
    IN p_nombre VARCHAR(100),
    IN p_apellido VARCHAR(100),
    IN p_dni VARCHAR(100),
    IN p_fecha_nacimiento DATE,
    IN p_telefono VARCHAR(100),
    IN p_direccion VARCHAR(200)
)
BEGIN
    IF NOT EXISTS (SELECT 1 FROM Paciente WHERE id_paciente = p_id_paciente) THEN
        SIGNAL SQLSTATE '45000'
		SET MESSAGE_TEXT = 'id_paciente invalido';
    END IF;
    UPDATE Paciente
    SET nombre = p_nombre,
        apellido = p_apellido,
        dni = p_dni,
        fecha_nacimiento = p_fecha_nacimiento,
        telefono = p_telefono,
        direccion = p_direccion
    WHERE id_paciente = p_id_paciente;
END $$
DELIMITER ;

DELIMITER $$
CREATE PROCEDURE ActualizarMedico(
    IN p_id_medico INT,
    IN p_nombre VARCHAR(100),
    IN p_apellido VARCHAR(100),
    IN p_dni VARCHAR(100),
    IN p_matricula VARCHAR(100),
    IN p_telefono VARCHAR(100),
    IN p_id_especialidad INT
)
BEGIN
    IF NOT EXISTS (SELECT 1 FROM Medico WHERE id_medico = p_id_medico) THEN
        SIGNAL SQLSTATE '45000'
		SET MESSAGE_TEXT = 'id_medico invalido';
    END IF;
    UPDATE Medico
    SET nombre = p_nombre,
        apellido = p_apellido,
        dni = p_dni,
        matricula = p_matricula,
        telefono = p_telefono,
        id_especialidad = p_id_especialidad
    WHERE id_medico = p_id_medico;
END $$
DELIMITER ;



-- triggers 
DELIMITER $$
	CREATE TRIGGER validar_turnos_medico
	BEFORE INSERT ON Turno
	FOR EACH ROW
BEGIN
    IF EXISTS (SELECT 1 FROM Turno WHERE id_medico = NEW.id_medico AND fecha = NEW.fecha AND id_horario = NEW.id_horario AND estado='PROGRAMADO') THEN
        SIGNAL SQLSTATE '45000'
		SET MESSAGE_TEXT = 'El médico ya tiene un turno en ese horario y fecha';
    END IF;
END $$
DELIMITER ;



-- insertar datos
-- Insertar 10 especialidades
INSERT INTO Especialidad(nombre) VALUES
('Cardiología'),('Pediatría'),('Dermatología'),('Neurología'),('Traumatología'),
('Oftalmología'),('Ginecología'),('Oncología'),('Urología'),('Endocrinología');

-- Insertar 10 médicos (cada uno con una especialidad distinta)
INSERT INTO Medico(nombre,apellido,dni,matricula,telefono,id_especialidad) VALUES
('Juan','Pérez','1001','MAT1001','111-111',1),
('María','Gómez','1002','MAT1002','222-222',2),
('Carlos','Fernández','1003','MAT1003','333-333',3),
('Laura','Martínez','1004','MAT1004','444-444',4),
('José','Rodríguez','1005','MAT1005','555-555',5),
('Ana','López','1006','MAT1006','666-666',6),
('Miguel','Sánchez','1007','MAT1007','777-777',7),
('Lucía','Romero','1008','MAT1008','888-888',8),
('Pedro','Torres','1009','MAT1009','999-999',9),
('Sofía','Silva','1010','MAT1010','1010-1010',10);

-- Insertar 10 pacientes
INSERT INTO Paciente(nombre,apellido,dni,fecha_nacimiento,telefono,direccion) VALUES
('Ricardo','Herbas','2001','1990-01-01','111-111','Dir1'),
('Valentina','Suárez','2002','1991-02-02','222-222','Dir2'),
('Martín','Castro','2003','1992-03-03','333-333','Dir3'),
('Camila','Vega','2004','1993-04-04','444-444','Dir4'),
('Diego','Morales','2005','1994-05-05','555-555','Dir5'),
('Florencia','Navarro','2006','1995-06-06','666-666','Dir6'),
('Julián','Aguilar','2007','1996-07-07','777-777','Dir7'),
('Carolina','Mendoza','2008','1997-08-08','888-888','Dir8'),
('Sebastián','Domínguez','2009','1998-09-09','999-999','Dir9'),
('Paula','Ríos','2010','1999-10-10','1010-1010','Dir10');

-- Insertar horarios (cada media hora de 08:00 a 12:30)
INSERT INTO Horario(hora) VALUES
('08:00:00'),('08:30:00'),
('09:00:00'),('09:30:00'),
('10:00:00'),('10:30:00'),
('11:00:00'),('11:30:00'),
('12:00:00'),('12:30:00');

-- Insertar 10 turnos por cada paciente en distintos días
-- Paciente1 (Ricardo Herbas)
INSERT INTO Turno(id_horario,id_paciente,id_medico,fecha,estado,motivo) VALUES
(1,1,2,'2025-11-19','PROGRAMADO','Consulta'),
(2,1,3,'2025-11-19','PROGRAMADO','Chequeo'),
(3,1,4,'2025-11-19','PROGRAMADO','Control'),
(4,1,5,'2025-11-20','PROGRAMADO','Seguimiento'),
(5,1,6,'2025-11-20','PROGRAMADO','Estudio'),
(6,1,7,'2025-11-20','PROGRAMADO','Consulta'),
(7,1,8,'2025-11-20','PROGRAMADO','Chequeo'),
(8,1,9,'2025-11-21','PROGRAMADO','Control'),
(9,1,10,'2025-11-21','PROGRAMADO','Seguimiento'),
(10,1,1,'2025-11-21','PROGRAMADO','Estudio');

-- Paciente2 (Valentina Suárez)
INSERT INTO Turno(id_horario,id_paciente,id_medico,fecha,estado,motivo) VALUES
(1,2,3,'2025-11-19','PROGRAMADO','Consulta'),
(2,2,4,'2025-11-19','PROGRAMADO','Chequeo'),
(3,2,5,'2025-11-19','PROGRAMADO','Control'),
(4,2,6,'2025-11-20','PROGRAMADO','Seguimiento'),
(5,2,7,'2025-11-20','PROGRAMADO','Estudio'),
(6,2,8,'2025-11-20','PROGRAMADO','Consulta'),
(7,2,9,'2025-11-20','PROGRAMADO','Chequeo'),
(8,2,10,'2025-11-21','PROGRAMADO','Control'),
(9,2,1,'2025-11-21','PROGRAMADO','Seguimiento'),
(10,2,2,'2025-11-21','PROGRAMADO','Estudio');

-- Paciente3 (Martín Castro)
INSERT INTO Turno(id_horario,id_paciente,id_medico,fecha,estado,motivo) VALUES
(1,3,4,'2025-11-19','PROGRAMADO','Consulta'),
(2,3,5,'2025-11-19','PROGRAMADO','Chequeo'),
(3,3,6,'2025-11-19','PROGRAMADO','Control'),
(4,3,7,'2025-11-20','PROGRAMADO','Seguimiento'),
(5,3,8,'2025-11-20','PROGRAMADO','Estudio'),
(6,3,9,'2025-11-20','PROGRAMADO','Consulta'),
(7,3,10,'2025-11-20','PROGRAMADO','Chequeo'),
(8,3,1,'2025-11-21','PROGRAMADO','Control'),
(9,3,2,'2025-11-21','PROGRAMADO','Seguimiento'),
(10,3,3,'2025-11-21','PROGRAMADO','Estudio');

-- Paciente4 (Camila Vega)
INSERT INTO Turno(id_horario,id_paciente,id_medico,fecha,estado,motivo) VALUES
(1,4,5,'2025-11-19','PROGRAMADO','Consulta'),
(2,4,6,'2025-11-19','PROGRAMADO','Chequeo'),
(3,4,7,'2025-11-19','PROGRAMADO','Control'),
(4,4,8,'2025-11-20','PROGRAMADO','Seguimiento'),
(5,4,9,'2025-11-20','PROGRAMADO','Estudio'),
(6,4,10,'2025-11-20','PROGRAMADO','Consulta'),
(7,4,1,'2025-11-20','PROGRAMADO','Chequeo'),
(8,4,2,'2025-11-21','PROGRAMADO','Control'),
(9,4,3,'2025-11-21','PROGRAMADO','Seguimiento'),
(10,4,4,'2025-11-21','PROGRAMADO','Estudio');

-- Paciente5 (Diego Morales)
INSERT INTO Turno(id_horario,id_paciente,id_medico,fecha,estado,motivo) VALUES
(1,5,6,'2025-11-19','PROGRAMADO','Consulta'),
(2,5,7,'2025-11-19','PROGRAMADO','Chequeo'),
(3,5,8,'2025-11-19','PROGRAMADO','Control'),
(4,5,9,'2025-11-20','PROGRAMADO','Seguimiento'),
(5,5,10,'2025-11-20','PROGRAMADO','Estudio'),
(6,5,1,'2025-11-20','PROGRAMADO','Consulta'),
(7,5,2,'2025-11-20','PROGRAMADO','Chequeo'),
(8,5,3,'2025-11-21','PROGRAMADO','Control'),
(9,5,4,'2025-11-21','PROGRAMADO','Seguimiento'),
(10,5,5,'2025-11-21','PROGRAMADO','Estudio');

-- Paciente6 (Florencia Navarro)
INSERT INTO Turno(id_horario,id_paciente,id_medico,fecha,estado,motivo) VALUES
(1,6,7,'2025-11-19','PROGRAMADO','Consulta'),
(2,6,8,'2025-11-19','PROGRAMADO','Chequeo'),
(3,6,9,'2025-11-19','PROGRAMADO','Control'),
(4,6,10,'2025-11-20','PROGRAMADO','Seguimiento'),
(5,6,1,'2025-11-20','PROGRAMADO','Estudio'),
(6,6,2,'2025-11-20','PROGRAMADO','Consulta'),
(7,6,3,'2025-11-20','PROGRAMADO','Chequeo'),
(8,6,4,'2025-11-21','PROGRAMADO','Control'),
(9,6,5,'2025-11-21','PROGRAMADO','Seguimiento'),
(10,6,6,'2025-11-21','PROGRAMADO','Estudio');

-- Paciente7 (Julián Aguilar)
INSERT INTO Turno(id_horario,id_paciente,id_medico,fecha,estado,motivo) VALUES
(1,7,8,'2025-11-19','PROGRAMADO','Consulta'),
(2,7,9,'2025-11-19','PROGRAMADO','Chequeo'),
(3,7,10,'2025-11-19','PROGRAMADO','Control'),
(4,7,1,'2025-11-20','PROGRAMADO','Seguimiento'),
(5,7,2,'2025-11-20','PROGRAMADO','Estudio'),
(6,7,3,'2025-11-20','PROGRAMADO','Consulta'),
(7,7,4,'2025-11-20','PROGRAMADO','Chequeo'),
(8,7,5,'2025-11-21','PROGRAMADO','Control'),
(9,7,6,'2025-11-21','PROGRAMADO','Seguimiento'),
(10,7,7,'2025-11-21','PROGRAMADO','Estudio');

-- Paciente8 (Carolina Mendoza)
INSERT INTO Turno(id_horario,id_paciente,id_medico,fecha,estado,motivo) VALUES
(1,8,9,'2025-11-19','PROGRAMADO','Consulta'),
(2,8,10,'2025-11-19','PROGRAMADO','Chequeo'),
(3,8,1,'2025-11-19','PROGRAMADO','Control'),
(4,8,2,'2025-11-20','PROGRAMADO','Seguimiento'),
(5,8,3,'2025-11-20','PROGRAMADO','Estudio'),
(6,8,4,'2025-11-20','PROGRAMADO','Consulta'),
(7,8,5,'2025-11-20','PROGRAMADO','Chequeo'),
(8,8,6,'2025-11-21','PROGRAMADO','Control'),
(9,8,7,'2025-11-21','PROGRAMADO','Seguimiento'),
(10,8,8,'2025-11-21','PROGRAMADO','Estudio');

-- Paciente9 (Sebastián Domínguez)
INSERT INTO Turno(id_horario,id_paciente,id_medico,fecha,estado,motivo) VALUES
(1,9,10,'2025-11-19','PROGRAMADO','Consulta'),
(2,9,1,'2025-11-19','PROGRAMADO','Chequeo'),
(3,9,2,'2025-11-19','PROGRAMADO','Control'),
(4,9,3,'2025-11-20','PROGRAMADO','Seguimiento'),
(5,9,4,'2025-11-20','PROGRAMADO','Estudio'),
(6,9,5,'2025-11-20','PROGRAMADO','Consulta'),
(7,9,6,'2025-11-20','PROGRAMADO','Chequeo'),
(8,9,7,'2025-11-21','PROGRAMADO','Control'),
(9,9,8,'2025-11-21','PROGRAMADO','Seguimiento'),
(10,9,9,'2025-11-21','PROGRAMADO','Estudio');

-- Paciente10 (Paula Ríos)
INSERT INTO Turno(id_horario,id_paciente,id_medico,fecha,estado,motivo) VALUES
(1,10,1,'2025-11-19','PROGRAMADO','Consulta'),
(2,10,2,'2025-11-19','PROGRAMADO','Chequeo'),
(3,10,3,'2025-11-19','PROGRAMADO','Control'),
(4,10,4,'2025-11-20','PROGRAMADO','Seguimiento'),
(5,10,5,'2025-11-20','PROGRAMADO','Estudio'),
(6,10,6,'2025-11-20','PROGRAMADO','Consulta'),
(7,10,7,'2025-11-20','PROGRAMADO','Chequeo'),
(8,10,8,'2025-11-21','PROGRAMADO','Control'),
(9,10,9,'2025-11-21','PROGRAMADO','Seguimiento'),
(10,10,10,'2025-11-21','PROGRAMADO','Estudio');



