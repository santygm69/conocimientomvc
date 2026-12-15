-- =========================================================================
-- PROCEDIMIENTOS ALMACENADOS CRUD COMPLETOS (25 TABLAS) - DBventasRopaNathala
-- =========================================================================
USE DBventasRopaNathala;

DELIMITER $$

-- 1. TABLA: disenadores
DROP PROCEDURE IF EXISTS sp_GetAllDisenador$$
CREATE PROCEDURE sp_GetAllDisenador()
BEGIN
    SELECT id_disenador, nombres, apellidos, especialidad, formacion_academica, anios_experiencia, estilo_caracteristico, reconocimientos
    FROM disenadores
    ORDER BY id_disenador DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetDisenadorById$$
CREATE PROCEDURE sp_GetDisenadorById(IN p_id_disenador INT)
BEGIN
    SELECT id_disenador, nombres, apellidos, especialidad, formacion_academica, anios_experiencia, estilo_caracteristico, reconocimientos
    FROM disenadores
    WHERE id_disenador = p_id_disenador;
END$$

DROP PROCEDURE IF EXISTS sp_InsertDisenador$$
CREATE PROCEDURE sp_InsertDisenador(
    IN p_nombres VARCHAR(100),
    IN p_apellidos VARCHAR(100),
    IN p_especialidad VARCHAR(100),
    IN p_formacion_academica VARCHAR(200),
    IN p_anios_experiencia INT,
    IN p_estilo_caracteristico VARCHAR(200),
    IN p_reconocimientos TEXT
)
BEGIN
    INSERT INTO disenadores (nombres, apellidos, especialidad, formacion_academica, anios_experiencia, estilo_caracteristico, reconocimientos)
    VALUES (p_nombres, p_apellidos, p_especialidad, p_formacion_academica, p_anios_experiencia, p_estilo_caracteristico, p_reconocimientos);
END$$

DROP PROCEDURE IF EXISTS sp_UpdateDisenador$$
CREATE PROCEDURE sp_UpdateDisenador(
    IN p_id_disenador INT,
    IN p_nombres VARCHAR(100),
    IN p_apellidos VARCHAR(100),
    IN p_especialidad VARCHAR(100),
    IN p_formacion_academica VARCHAR(200),
    IN p_anios_experiencia INT,
    IN p_estilo_caracteristico VARCHAR(200),
    IN p_reconocimientos TEXT
)
BEGIN
    UPDATE disenadores
    SET nombres = p_nombres,
        apellidos = p_apellidos,
        especialidad = p_especialidad,
        formacion_academica = p_formacion_academica,
        anios_experiencia = p_anios_experiencia,
        estilo_caracteristico = p_estilo_caracteristico,
        reconocimientos = p_reconocimientos
    WHERE id_disenador = p_id_disenador;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteDisenador$$
CREATE PROCEDURE sp_DeleteDisenador(IN p_id_disenador INT)
BEGIN
    DELETE FROM disenadores
    WHERE id_disenador = p_id_disenador;
END$$

-- 2. TABLA: materiales
DROP PROCEDURE IF EXISTS sp_GetAllMaterial$$
CREATE PROCEDURE sp_GetAllMaterial()
BEGIN
    SELECT id_material, codigo, tipo, nombre, descripcion, composicion, origen, proveedor, unidad_medida, precio_unitario, tiempo_abastecimiento, stock_minimo
    FROM materiales
    ORDER BY id_material DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetMaterialById$$
CREATE PROCEDURE sp_GetMaterialById(IN p_id_material INT)
BEGIN
    SELECT id_material, codigo, tipo, nombre, descripcion, composicion, origen, proveedor, unidad_medida, precio_unitario, tiempo_abastecimiento, stock_minimo
    FROM materiales
    WHERE id_material = p_id_material;
END$$

DROP PROCEDURE IF EXISTS sp_InsertMaterial$$
CREATE PROCEDURE sp_InsertMaterial(
    IN p_codigo VARCHAR(30),
    IN p_tipo VARCHAR(50),
    IN p_nombre VARCHAR(100),
    IN p_descripcion TEXT,
    IN p_composicion VARCHAR(200),
    IN p_origen VARCHAR(100),
    IN p_proveedor VARCHAR(100),
    IN p_unidad_medida VARCHAR(30),
    IN p_precio_unitario DECIMAL(10,2),
    IN p_tiempo_abastecimiento INT,
    IN p_stock_minimo INT
)
BEGIN
    INSERT INTO materiales (codigo, tipo, nombre, descripcion, composicion, origen, proveedor, unidad_medida, precio_unitario, tiempo_abastecimiento, stock_minimo)
    VALUES (p_codigo, p_tipo, p_nombre, p_descripcion, p_composicion, p_origen, p_proveedor, p_unidad_medida, p_precio_unitario, p_tiempo_abastecimiento, p_stock_minimo);
END$$

DROP PROCEDURE IF EXISTS sp_UpdateMaterial$$
CREATE PROCEDURE sp_UpdateMaterial(
    IN p_id_material INT,
    IN p_codigo VARCHAR(30),
    IN p_tipo VARCHAR(50),
    IN p_nombre VARCHAR(100),
    IN p_descripcion TEXT,
    IN p_composicion VARCHAR(200),
    IN p_origen VARCHAR(100),
    IN p_proveedor VARCHAR(100),
    IN p_unidad_medida VARCHAR(30),
    IN p_precio_unitario DECIMAL(10,2),
    IN p_tiempo_abastecimiento INT,
    IN p_stock_minimo INT
)
BEGIN
    UPDATE materiales
    SET codigo = p_codigo,
        tipo = p_tipo,
        nombre = p_nombre,
        descripcion = p_descripcion,
        composicion = p_composicion,
        origen = p_origen,
        proveedor = p_proveedor,
        unidad_medida = p_unidad_medida,
        precio_unitario = p_precio_unitario,
        tiempo_abastecimiento = p_tiempo_abastecimiento,
        stock_minimo = p_stock_minimo
    WHERE id_material = p_id_material;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteMaterial$$
CREATE PROCEDURE sp_DeleteMaterial(IN p_id_material INT)
BEGIN
    DELETE FROM materiales
    WHERE id_material = p_id_material;
END$$

-- 3. TABLA: tallas
DROP PROCEDURE IF EXISTS sp_GetAllTalla$$
CREATE PROCEDURE sp_GetAllTalla()
BEGIN
    SELECT id_talla, nombre_talla
    FROM tallas
    ORDER BY id_talla DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetTallaById$$
CREATE PROCEDURE sp_GetTallaById(IN p_id_talla INT)
BEGIN
    SELECT id_talla, nombre_talla
    FROM tallas
    WHERE id_talla = p_id_talla;
END$$

DROP PROCEDURE IF EXISTS sp_InsertTalla$$
CREATE PROCEDURE sp_InsertTalla(
    IN p_nombre_talla VARCHAR(20)
)
BEGIN
    INSERT INTO tallas (nombre_talla)
    VALUES (p_nombre_talla);
END$$

DROP PROCEDURE IF EXISTS sp_UpdateTalla$$
CREATE PROCEDURE sp_UpdateTalla(
    IN p_id_talla INT,
    IN p_nombre_talla VARCHAR(20)
)
BEGIN
    UPDATE tallas
    SET nombre_talla = p_nombre_talla
    WHERE id_talla = p_id_talla;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteTalla$$
CREATE PROCEDURE sp_DeleteTalla(IN p_id_talla INT)
BEGIN
    DELETE FROM tallas
    WHERE id_talla = p_id_talla;
END$$

-- 4. TABLA: colores
DROP PROCEDURE IF EXISTS sp_GetAllColor$$
CREATE PROCEDURE sp_GetAllColor()
BEGIN
    SELECT id_color, nombre_color
    FROM colores
    ORDER BY id_color DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetColorById$$
CREATE PROCEDURE sp_GetColorById(IN p_id_color INT)
BEGIN
    SELECT id_color, nombre_color
    FROM colores
    WHERE id_color = p_id_color;
END$$

DROP PROCEDURE IF EXISTS sp_InsertColor$$
CREATE PROCEDURE sp_InsertColor(
    IN p_nombre_color VARCHAR(50)
)
BEGIN
    INSERT INTO colores (nombre_color)
    VALUES (p_nombre_color);
END$$

DROP PROCEDURE IF EXISTS sp_UpdateColor$$
CREATE PROCEDURE sp_UpdateColor(
    IN p_id_color INT,
    IN p_nombre_color VARCHAR(50)
)
BEGIN
    UPDATE colores
    SET nombre_color = p_nombre_color
    WHERE id_color = p_id_color;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteColor$$
CREATE PROCEDURE sp_DeleteColor(IN p_id_color INT)
BEGIN
    DELETE FROM colores
    WHERE id_color = p_id_color;
END$$

-- 5. TABLA: talleres
DROP PROCEDURE IF EXISTS sp_GetAllTaller$$
CREATE PROCEDURE sp_GetAllTaller()
BEGIN
    SELECT id_taller, codigo, nombre, direccion, telefono, correo, contacto_principal, especialidad, capacidad_produccion, calidad_habitual, condiciones_contractuales
    FROM talleres
    ORDER BY id_taller DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetTallerById$$
CREATE PROCEDURE sp_GetTallerById(IN p_id_taller INT)
BEGIN
    SELECT id_taller, codigo, nombre, direccion, telefono, correo, contacto_principal, especialidad, capacidad_produccion, calidad_habitual, condiciones_contractuales
    FROM talleres
    WHERE id_taller = p_id_taller;
END$$

DROP PROCEDURE IF EXISTS sp_InsertTaller$$
CREATE PROCEDURE sp_InsertTaller(
    IN p_codigo VARCHAR(30),
    IN p_nombre VARCHAR(150),
    IN p_direccion VARCHAR(200),
    IN p_telefono VARCHAR(50),
    IN p_correo VARCHAR(100),
    IN p_contacto_principal VARCHAR(100),
    IN p_especialidad VARCHAR(100),
    IN p_capacidad_produccion INT,
    IN p_calidad_habitual VARCHAR(50),
    IN p_condiciones_contractuales TEXT
)
BEGIN
    INSERT INTO talleres (codigo, nombre, direccion, telefono, correo, contacto_principal, especialidad, capacidad_produccion, calidad_habitual, condiciones_contractuales)
    VALUES (p_codigo, p_nombre, p_direccion, p_telefono, p_correo, p_contacto_principal, p_especialidad, p_capacidad_produccion, p_calidad_habitual, p_condiciones_contractuales);
END$$

DROP PROCEDURE IF EXISTS sp_UpdateTaller$$
CREATE PROCEDURE sp_UpdateTaller(
    IN p_id_taller INT,
    IN p_codigo VARCHAR(30),
    IN p_nombre VARCHAR(150),
    IN p_direccion VARCHAR(200),
    IN p_telefono VARCHAR(50),
    IN p_correo VARCHAR(100),
    IN p_contacto_principal VARCHAR(100),
    IN p_especialidad VARCHAR(100),
    IN p_capacidad_produccion INT,
    IN p_calidad_habitual VARCHAR(50),
    IN p_condiciones_contractuales TEXT
)
BEGIN
    UPDATE talleres
    SET codigo = p_codigo,
        nombre = p_nombre,
        direccion = p_direccion,
        telefono = p_telefono,
        correo = p_correo,
        contacto_principal = p_contacto_principal,
        especialidad = p_especialidad,
        capacidad_produccion = p_capacidad_produccion,
        calidad_habitual = p_calidad_habitual,
        condiciones_contractuales = p_condiciones_contractuales
    WHERE id_taller = p_id_taller;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteTaller$$
CREATE PROCEDURE sp_DeleteTaller(IN p_id_taller INT)
BEGIN
    DELETE FROM talleres
    WHERE id_taller = p_id_taller;
END$$

-- 6. TABLA: tiendas
DROP PROCEDURE IF EXISTS sp_GetAllTienda$$
CREATE PROCEDURE sp_GetAllTienda()
BEGIN
    SELECT id_tienda, codigo, nombre, ubicacion, tamanio, fecha_apertura, horario, responsable, numero_empleados, ventas_promedio, capacidad_almacenamiento
    FROM tiendas
    ORDER BY id_tienda DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetTiendaById$$
CREATE PROCEDURE sp_GetTiendaById(IN p_id_tienda INT)
BEGIN
    SELECT id_tienda, codigo, nombre, ubicacion, tamanio, fecha_apertura, horario, responsable, numero_empleados, ventas_promedio, capacidad_almacenamiento
    FROM tiendas
    WHERE id_tienda = p_id_tienda;
END$$

DROP PROCEDURE IF EXISTS sp_InsertTienda$$
CREATE PROCEDURE sp_InsertTienda(
    IN p_codigo VARCHAR(30),
    IN p_nombre VARCHAR(100),
    IN p_ubicacion VARCHAR(150),
    IN p_tamanio DECIMAL(10,2),
    IN p_fecha_apertura DATE,
    IN p_horario VARCHAR(100),
    IN p_responsable VARCHAR(100),
    IN p_numero_empleados INT,
    IN p_ventas_promedio DECIMAL(12,2),
    IN p_capacidad_almacenamiento INT
)
BEGIN
    INSERT INTO tiendas (codigo, nombre, ubicacion, tamanio, fecha_apertura, horario, responsable, numero_empleados, ventas_promedio, capacidad_almacenamiento)
    VALUES (p_codigo, p_nombre, p_ubicacion, p_tamanio, p_fecha_apertura, p_horario, p_responsable, p_numero_empleados, p_ventas_promedio, p_capacidad_almacenamiento);
END$$

DROP PROCEDURE IF EXISTS sp_UpdateTienda$$
CREATE PROCEDURE sp_UpdateTienda(
    IN p_id_tienda INT,
    IN p_codigo VARCHAR(30),
    IN p_nombre VARCHAR(100),
    IN p_ubicacion VARCHAR(150),
    IN p_tamanio DECIMAL(10,2),
    IN p_fecha_apertura DATE,
    IN p_horario VARCHAR(100),
    IN p_responsable VARCHAR(100),
    IN p_numero_empleados INT,
    IN p_ventas_promedio DECIMAL(12,2),
    IN p_capacidad_almacenamiento INT
)
BEGIN
    UPDATE tiendas
    SET codigo = p_codigo,
        nombre = p_nombre,
        ubicacion = p_ubicacion,
        tamanio = p_tamanio,
        fecha_apertura = p_fecha_apertura,
        horario = p_horario,
        responsable = p_responsable,
        numero_empleados = p_numero_empleados,
        ventas_promedio = p_ventas_promedio,
        capacidad_almacenamiento = p_capacidad_almacenamiento
    WHERE id_tienda = p_id_tienda;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteTienda$$
CREATE PROCEDURE sp_DeleteTienda(IN p_id_tienda INT)
BEGIN
    DELETE FROM tiendas
    WHERE id_tienda = p_id_tienda;
END$$

-- 7. TABLA: clientes
DROP PROCEDURE IF EXISTS sp_GetAllCliente$$
CREATE PROCEDURE sp_GetAllCliente()
BEGIN
    SELECT id_cliente, documento, nombre, telefono, correo
    FROM clientes
    ORDER BY id_cliente DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetClienteById$$
CREATE PROCEDURE sp_GetClienteById(IN p_id_cliente INT)
BEGIN
    SELECT id_cliente, documento, nombre, telefono, correo
    FROM clientes
    WHERE id_cliente = p_id_cliente;
END$$

DROP PROCEDURE IF EXISTS sp_InsertCliente$$
CREATE PROCEDURE sp_InsertCliente(
    IN p_documento VARCHAR(30),
    IN p_nombre VARCHAR(100),
    IN p_telefono VARCHAR(30),
    IN p_correo VARCHAR(100)
)
BEGIN
    INSERT INTO clientes (documento, nombre, telefono, correo)
    VALUES (p_documento, p_nombre, p_telefono, p_correo);
END$$

DROP PROCEDURE IF EXISTS sp_UpdateCliente$$
CREATE PROCEDURE sp_UpdateCliente(
    IN p_id_cliente INT,
    IN p_documento VARCHAR(30),
    IN p_nombre VARCHAR(100),
    IN p_telefono VARCHAR(30),
    IN p_correo VARCHAR(100)
)
BEGIN
    UPDATE clientes
    SET documento = p_documento,
        nombre = p_nombre,
        telefono = p_telefono,
        correo = p_correo
    WHERE id_cliente = p_id_cliente;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteCliente$$
CREATE PROCEDURE sp_DeleteCliente(IN p_id_cliente INT)
BEGIN
    DELETE FROM clientes
    WHERE id_cliente = p_id_cliente;
END$$

-- 8. TABLA: colecciones
DROP PROCEDURE IF EXISTS sp_GetAllColeccion$$
CREATE PROCEDURE sp_GetAllColeccion()
BEGIN
    SELECT id_coleccion, nombre, temporada, anio, concepto_creativo, segmento_objetivo, fecha_lanzamiento, responsable_creativo, estado, id_disenador
    FROM colecciones
    ORDER BY id_coleccion DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetColeccionById$$
CREATE PROCEDURE sp_GetColeccionById(IN p_id_coleccion INT)
BEGIN
    SELECT id_coleccion, nombre, temporada, anio, concepto_creativo, segmento_objetivo, fecha_lanzamiento, responsable_creativo, estado, id_disenador
    FROM colecciones
    WHERE id_coleccion = p_id_coleccion;
END$$

DROP PROCEDURE IF EXISTS sp_InsertColeccion$$
CREATE PROCEDURE sp_InsertColeccion(
    IN p_nombre VARCHAR(100),
    IN p_temporada VARCHAR(50),
    IN p_anio INT,
    IN p_concepto_creativo TEXT,
    IN p_segmento_objetivo VARCHAR(100),
    IN p_fecha_lanzamiento DATE,
    IN p_responsable_creativo VARCHAR(100),
    IN p_estado VARCHAR(50),
    IN p_id_disenador INT
)
BEGIN
    INSERT INTO colecciones (nombre, temporada, anio, concepto_creativo, segmento_objetivo, fecha_lanzamiento, responsable_creativo, estado, id_disenador)
    VALUES (p_nombre, p_temporada, p_anio, p_concepto_creativo, p_segmento_objetivo, p_fecha_lanzamiento, p_responsable_creativo, p_estado, p_id_disenador);
END$$

DROP PROCEDURE IF EXISTS sp_UpdateColeccion$$
CREATE PROCEDURE sp_UpdateColeccion(
    IN p_id_coleccion INT,
    IN p_nombre VARCHAR(100),
    IN p_temporada VARCHAR(50),
    IN p_anio INT,
    IN p_concepto_creativo TEXT,
    IN p_segmento_objetivo VARCHAR(100),
    IN p_fecha_lanzamiento DATE,
    IN p_responsable_creativo VARCHAR(100),
    IN p_estado VARCHAR(50),
    IN p_id_disenador INT
)
BEGIN
    UPDATE colecciones
    SET nombre = p_nombre,
        temporada = p_temporada,
        anio = p_anio,
        concepto_creativo = p_concepto_creativo,
        segmento_objetivo = p_segmento_objetivo,
        fecha_lanzamiento = p_fecha_lanzamiento,
        responsable_creativo = p_responsable_creativo,
        estado = p_estado,
        id_disenador = p_id_disenador
    WHERE id_coleccion = p_id_coleccion;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteColeccion$$
CREATE PROCEDURE sp_DeleteColeccion(IN p_id_coleccion INT)
BEGIN
    DELETE FROM colecciones
    WHERE id_coleccion = p_id_coleccion;
END$$

-- 9. TABLA: prendas
DROP PROCEDURE IF EXISTS sp_GetAllPrenda$$
CREATE PROCEDURE sp_GetAllPrenda()
BEGIN
    SELECT id_prenda, codigo, nombre, categoria, linea, temporada, descripcion, precio_venta, id_disenador
    FROM prendas
    ORDER BY id_prenda DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetPrendaById$$
CREATE PROCEDURE sp_GetPrendaById(IN p_id_prenda INT)
BEGIN
    SELECT id_prenda, codigo, nombre, categoria, linea, temporada, descripcion, precio_venta, id_disenador
    FROM prendas
    WHERE id_prenda = p_id_prenda;
END$$

DROP PROCEDURE IF EXISTS sp_InsertPrenda$$
CREATE PROCEDURE sp_InsertPrenda(
    IN p_codigo VARCHAR(30),
    IN p_nombre VARCHAR(100),
    IN p_categoria VARCHAR(50),
    IN p_linea VARCHAR(50),
    IN p_temporada VARCHAR(50),
    IN p_descripcion TEXT,
    IN p_precio_venta DECIMAL(12,2),
    IN p_id_disenador INT
)
BEGIN
    INSERT INTO prendas (codigo, nombre, categoria, linea, temporada, descripcion, precio_venta, id_disenador)
    VALUES (p_codigo, p_nombre, p_categoria, p_linea, p_temporada, p_descripcion, p_precio_venta, p_id_disenador);
END$$

DROP PROCEDURE IF EXISTS sp_UpdatePrenda$$
CREATE PROCEDURE sp_UpdatePrenda(
    IN p_id_prenda INT,
    IN p_codigo VARCHAR(30),
    IN p_nombre VARCHAR(100),
    IN p_categoria VARCHAR(50),
    IN p_linea VARCHAR(50),
    IN p_temporada VARCHAR(50),
    IN p_descripcion TEXT,
    IN p_precio_venta DECIMAL(12,2),
    IN p_id_disenador INT
)
BEGIN
    UPDATE prendas
    SET codigo = p_codigo,
        nombre = p_nombre,
        categoria = p_categoria,
        linea = p_linea,
        temporada = p_temporada,
        descripcion = p_descripcion,
        precio_venta = p_precio_venta,
        id_disenador = p_id_disenador
    WHERE id_prenda = p_id_prenda;
END$$

DROP PROCEDURE IF EXISTS sp_DeletePrenda$$
CREATE PROCEDURE sp_DeletePrenda(IN p_id_prenda INT)
BEGIN
    DELETE FROM prendas
    WHERE id_prenda = p_id_prenda;
END$$

-- 10. TABLA: prenda_material
DROP PROCEDURE IF EXISTS sp_GetAllPrendaMaterial$$
CREATE PROCEDURE sp_GetAllPrendaMaterial()
BEGIN
    SELECT id_prenda_material, id_prenda, id_material, cantidad
    FROM prenda_material
    ORDER BY id_prenda_material DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetPrendaMaterialById$$
CREATE PROCEDURE sp_GetPrendaMaterialById(IN p_id_prenda_material INT)
BEGIN
    SELECT id_prenda_material, id_prenda, id_material, cantidad
    FROM prenda_material
    WHERE id_prenda_material = p_id_prenda_material;
END$$

DROP PROCEDURE IF EXISTS sp_InsertPrendaMaterial$$
CREATE PROCEDURE sp_InsertPrendaMaterial(
    IN p_id_prenda INT,
    IN p_id_material INT,
    IN p_cantidad DECIMAL(10,2)
)
BEGIN
    INSERT INTO prenda_material (id_prenda, id_material, cantidad)
    VALUES (p_id_prenda, p_id_material, p_cantidad);
END$$

DROP PROCEDURE IF EXISTS sp_UpdatePrendaMaterial$$
CREATE PROCEDURE sp_UpdatePrendaMaterial(
    IN p_id_prenda_material INT,
    IN p_id_prenda INT,
    IN p_id_material INT,
    IN p_cantidad DECIMAL(10,2)
)
BEGIN
    UPDATE prenda_material
    SET id_prenda = p_id_prenda,
        id_material = p_id_material,
        cantidad = p_cantidad
    WHERE id_prenda_material = p_id_prenda_material;
END$$

DROP PROCEDURE IF EXISTS sp_DeletePrendaMaterial$$
CREATE PROCEDURE sp_DeletePrendaMaterial(IN p_id_prenda_material INT)
BEGIN
    DELETE FROM prenda_material
    WHERE id_prenda_material = p_id_prenda_material;
END$$

-- 11. TABLA: prenda_talla
DROP PROCEDURE IF EXISTS sp_GetAllPrendaTalla$$
CREATE PROCEDURE sp_GetAllPrendaTalla()
BEGIN
    SELECT id_prenda, id_talla
    FROM prenda_talla
    ORDER BY id_prenda DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetPrendaTallaById$$
CREATE PROCEDURE sp_GetPrendaTallaById(IN p_id_prenda INT, IN p_id_talla INT)
BEGIN
    SELECT id_prenda, id_talla
    FROM prenda_talla
    WHERE id_prenda = p_id_prenda AND id_talla = p_id_talla;
END$$

DROP PROCEDURE IF EXISTS sp_InsertPrendaTalla$$
CREATE PROCEDURE sp_InsertPrendaTalla(
    IN p_id_prenda INT,
    IN p_id_talla INT
)
BEGIN
    INSERT INTO prenda_talla (id_prenda, id_talla)
    VALUES (p_id_prenda, p_id_talla);
END$$

DROP PROCEDURE IF EXISTS sp_DeletePrendaTalla$$
CREATE PROCEDURE sp_DeletePrendaTalla(IN p_id_prenda INT, IN p_id_talla INT)
BEGIN
    DELETE FROM prenda_talla
    WHERE id_prenda = p_id_prenda AND id_talla = p_id_talla;
END$$

-- 12. TABLA: prenda_color
DROP PROCEDURE IF EXISTS sp_GetAllPrendaColor$$
CREATE PROCEDURE sp_GetAllPrendaColor()
BEGIN
    SELECT id_prenda, id_color
    FROM prenda_color
    ORDER BY id_prenda DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetPrendaColorById$$
CREATE PROCEDURE sp_GetPrendaColorById(IN p_id_prenda INT, IN p_id_color INT)
BEGIN
    SELECT id_prenda, id_color
    FROM prenda_color
    WHERE id_prenda = p_id_prenda AND id_color = p_id_color;
END$$

DROP PROCEDURE IF EXISTS sp_InsertPrendaColor$$
CREATE PROCEDURE sp_InsertPrendaColor(
    IN p_id_prenda INT,
    IN p_id_color INT
)
BEGIN
    INSERT INTO prenda_color (id_prenda, id_color)
    VALUES (p_id_prenda, p_id_color);
END$$

DROP PROCEDURE IF EXISTS sp_DeletePrendaColor$$
CREATE PROCEDURE sp_DeletePrendaColor(IN p_id_prenda INT, IN p_id_color INT)
BEGIN
    DELETE FROM prenda_color
    WHERE id_prenda = p_id_prenda AND id_color = p_id_color;
END$$

-- 13. TABLA: patrones
DROP PROCEDURE IF EXISTS sp_GetAllPatron$$
CREATE PROCEDURE sp_GetAllPatron()
BEGIN
    SELECT id_patron, codigo, id_prenda, version, descripcion, archivo_digital, fecha_creacion, modificaciones, observaciones
    FROM patrones
    ORDER BY id_patron DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetPatronById$$
CREATE PROCEDURE sp_GetPatronById(IN p_id_patron INT)
BEGIN
    SELECT id_patron, codigo, id_prenda, version, descripcion, archivo_digital, fecha_creacion, modificaciones, observaciones
    FROM patrones
    WHERE id_patron = p_id_patron;
END$$

DROP PROCEDURE IF EXISTS sp_InsertPatron$$
CREATE PROCEDURE sp_InsertPatron(
    IN p_codigo VARCHAR(30),
    IN p_id_prenda INT,
    IN p_version VARCHAR(20),
    IN p_descripcion TEXT,
    IN p_archivo_digital VARCHAR(255),
    IN p_fecha_creacion DATE,
    IN p_modificaciones TEXT,
    IN p_observaciones TEXT
)
BEGIN
    INSERT INTO patrones (codigo, id_prenda, version, descripcion, archivo_digital, fecha_creacion, modificaciones, observaciones)
    VALUES (p_codigo, p_id_prenda, p_version, p_descripcion, p_archivo_digital, p_fecha_creacion, p_modificaciones, p_observaciones);
END$$

DROP PROCEDURE IF EXISTS sp_UpdatePatron$$
CREATE PROCEDURE sp_UpdatePatron(
    IN p_id_patron INT,
    IN p_codigo VARCHAR(30),
    IN p_id_prenda INT,
    IN p_version VARCHAR(20),
    IN p_descripcion TEXT,
    IN p_archivo_digital VARCHAR(255),
    IN p_fecha_creacion DATE,
    IN p_modificaciones TEXT,
    IN p_observaciones TEXT
)
BEGIN
    UPDATE patrones
    SET codigo = p_codigo,
        id_prenda = p_id_prenda,
        version = p_version,
        descripcion = p_descripcion,
        archivo_digital = p_archivo_digital,
        fecha_creacion = p_fecha_creacion,
        modificaciones = p_modificaciones,
        observaciones = p_observaciones
    WHERE id_patron = p_id_patron;
END$$

DROP PROCEDURE IF EXISTS sp_DeletePatron$$
CREATE PROCEDURE sp_DeletePatron(IN p_id_patron INT)
BEGIN
    DELETE FROM patrones
    WHERE id_patron = p_id_patron;
END$$

-- 14. TABLA: ordenes_produccion
DROP PROCEDURE IF EXISTS sp_GetAllOrdenProduccion$$
CREATE PROCEDURE sp_GetAllOrdenProduccion()
BEGIN
    SELECT id_orden, numero_orden, fecha, id_coleccion, id_taller, fecha_requerida, prioridad, estado
    FROM ordenes_produccion
    ORDER BY id_orden DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetOrdenProduccionById$$
CREATE PROCEDURE sp_GetOrdenProduccionById(IN p_id_orden INT)
BEGIN
    SELECT id_orden, numero_orden, fecha, id_coleccion, id_taller, fecha_requerida, prioridad, estado
    FROM ordenes_produccion
    WHERE id_orden = p_id_orden;
END$$

DROP PROCEDURE IF EXISTS sp_InsertOrdenProduccion$$
CREATE PROCEDURE sp_InsertOrdenProduccion(
    IN p_numero_orden VARCHAR(30),
    IN p_fecha DATE,
    IN p_id_coleccion INT,
    IN p_id_taller INT,
    IN p_fecha_requerida DATE,
    IN p_prioridad VARCHAR(30),
    IN p_estado VARCHAR(30)
)
BEGIN
    INSERT INTO ordenes_produccion (numero_orden, fecha, id_coleccion, id_taller, fecha_requerida, prioridad, estado)
    VALUES (p_numero_orden, p_fecha, p_id_coleccion, p_id_taller, p_fecha_requerida, p_prioridad, p_estado);
END$$

DROP PROCEDURE IF EXISTS sp_UpdateOrdenProduccion$$
CREATE PROCEDURE sp_UpdateOrdenProduccion(
    IN p_id_orden INT,
    IN p_numero_orden VARCHAR(30),
    IN p_fecha DATE,
    IN p_id_coleccion INT,
    IN p_id_taller INT,
    IN p_fecha_requerida DATE,
    IN p_prioridad VARCHAR(30),
    IN p_estado VARCHAR(30)
)
BEGIN
    UPDATE ordenes_produccion
    SET numero_orden = p_numero_orden,
        fecha = p_fecha,
        id_coleccion = p_id_coleccion,
        id_taller = p_id_taller,
        fecha_requerida = p_fecha_requerida,
        prioridad = p_prioridad,
        estado = p_estado
    WHERE id_orden = p_id_orden;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteOrdenProduccion$$
CREATE PROCEDURE sp_DeleteOrdenProduccion(IN p_id_orden INT)
BEGIN
    DELETE FROM ordenes_produccion
    WHERE id_orden = p_id_orden;
END$$

-- 15. TABLA: detalle_orden
DROP PROCEDURE IF EXISTS sp_GetAllDetalleOrden$$
CREATE PROCEDURE sp_GetAllDetalleOrden()
BEGIN
    SELECT id_detalle, id_orden, id_prenda, talla, color, cantidad
    FROM detalle_orden
    ORDER BY id_detalle DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetDetalleOrdenById$$
CREATE PROCEDURE sp_GetDetalleOrdenById(IN p_id_detalle INT)
BEGIN
    SELECT id_detalle, id_orden, id_prenda, talla, color, cantidad
    FROM detalle_orden
    WHERE id_detalle = p_id_detalle;
END$$

DROP PROCEDURE IF EXISTS sp_InsertDetalleOrden$$
CREATE PROCEDURE sp_InsertDetalleOrden(
    IN p_id_orden INT,
    IN p_id_prenda INT,
    IN p_talla VARCHAR(20),
    IN p_color VARCHAR(50),
    IN p_cantidad INT
)
BEGIN
    INSERT INTO detalle_orden (id_orden, id_prenda, talla, color, cantidad)
    VALUES (p_id_orden, p_id_prenda, p_talla, p_color, p_cantidad);
END$$

DROP PROCEDURE IF EXISTS sp_UpdateDetalleOrden$$
CREATE PROCEDURE sp_UpdateDetalleOrden(
    IN p_id_detalle INT,
    IN p_id_orden INT,
    IN p_id_prenda INT,
    IN p_talla VARCHAR(20),
    IN p_color VARCHAR(50),
    IN p_cantidad INT
)
BEGIN
    UPDATE detalle_orden
    SET id_orden = p_id_orden,
        id_prenda = p_id_prenda,
        talla = p_talla,
        color = p_color,
        cantidad = p_cantidad
    WHERE id_detalle = p_id_detalle;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteDetalleOrden$$
CREATE PROCEDURE sp_DeleteDetalleOrden(IN p_id_detalle INT)
BEGIN
    DELETE FROM detalle_orden
    WHERE id_detalle = p_id_detalle;
END$$

-- 16. TABLA: control_calidad
DROP PROCEDURE IF EXISTS sp_GetAllControlCalidad$$
CREATE PROCEDURE sp_GetAllControlCalidad()
BEGIN
    SELECT id_control, codigo_inspeccion, id_orden, fecha, inspector, aspectos_evaluados, defectos, porcentaje_rechazo, decision_final
    FROM control_calidad
    ORDER BY id_control DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetControlCalidadById$$
CREATE PROCEDURE sp_GetControlCalidadById(IN p_id_control INT)
BEGIN
    SELECT id_control, codigo_inspeccion, id_orden, fecha, inspector, aspectos_evaluados, defectos, porcentaje_rechazo, decision_final
    FROM control_calidad
    WHERE id_control = p_id_control;
END$$

DROP PROCEDURE IF EXISTS sp_InsertControlCalidad$$
CREATE PROCEDURE sp_InsertControlCalidad(
    IN p_codigo_inspeccion VARCHAR(30),
    IN p_id_orden INT,
    IN p_fecha DATE,
    IN p_inspector VARCHAR(100),
    IN p_aspectos_evaluados TEXT,
    IN p_defectos TEXT,
    IN p_porcentaje_rechazo DECIMAL(5,2),
    IN p_decision_final VARCHAR(50)
)
BEGIN
    INSERT INTO control_calidad (codigo_inspeccion, id_orden, fecha, inspector, aspectos_evaluados, defectos, porcentaje_rechazo, decision_final)
    VALUES (p_codigo_inspeccion, p_id_orden, p_fecha, p_inspector, p_aspectos_evaluados, p_defectos, p_porcentaje_rechazo, p_decision_final);
END$$

DROP PROCEDURE IF EXISTS sp_UpdateControlCalidad$$
CREATE PROCEDURE sp_UpdateControlCalidad(
    IN p_id_control INT,
    IN p_codigo_inspeccion VARCHAR(30),
    IN p_id_orden INT,
    IN p_fecha DATE,
    IN p_inspector VARCHAR(100),
    IN p_aspectos_evaluados TEXT,
    IN p_defectos TEXT,
    IN p_porcentaje_rechazo DECIMAL(5,2),
    IN p_decision_final VARCHAR(50)
)
BEGIN
    UPDATE control_calidad
    SET codigo_inspeccion = p_codigo_inspeccion,
        id_orden = p_id_orden,
        fecha = p_fecha,
        inspector = p_inspector,
        aspectos_evaluados = p_aspectos_evaluados,
        defectos = p_defectos,
        porcentaje_rechazo = p_porcentaje_rechazo,
        decision_final = p_decision_final
    WHERE id_control = p_id_control;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteControlCalidad$$
CREATE PROCEDURE sp_DeleteControlCalidad(IN p_id_control INT)
BEGIN
    DELETE FROM control_calidad
    WHERE id_control = p_id_control;
END$$

-- 17. TABLA: inventario_tienda
DROP PROCEDURE IF EXISTS sp_GetAllInventarioTienda$$
CREATE PROCEDURE sp_GetAllInventarioTienda()
BEGIN
    SELECT id_inventario, id_tienda, id_prenda, id_talla, id_color, cantidad, ubicacion_tienda, precio_actual, fecha_reposicion
    FROM inventario_tienda
    ORDER BY id_inventario DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetInventarioTiendaById$$
CREATE PROCEDURE sp_GetInventarioTiendaById(IN p_id_inventario INT)
BEGIN
    SELECT id_inventario, id_tienda, id_prenda, id_talla, id_color, cantidad, ubicacion_tienda, precio_actual, fecha_reposicion
    FROM inventario_tienda
    WHERE id_inventario = p_id_inventario;
END$$

DROP PROCEDURE IF EXISTS sp_InsertInventarioTienda$$
CREATE PROCEDURE sp_InsertInventarioTienda(
    IN p_id_tienda INT,
    IN p_id_prenda INT,
    IN p_id_talla INT,
    IN p_id_color INT,
    IN p_cantidad INT,
    IN p_ubicacion_tienda VARCHAR(100),
    IN p_precio_actual DECIMAL(12,2),
    IN p_fecha_reposicion DATE
)
BEGIN
    INSERT INTO inventario_tienda (id_tienda, id_prenda, id_talla, id_color, cantidad, ubicacion_tienda, precio_actual, fecha_reposicion)
    VALUES (p_id_tienda, p_id_prenda, p_id_talla, p_id_color, p_cantidad, p_ubicacion_tienda, p_precio_actual, p_fecha_reposicion);
END$$

DROP PROCEDURE IF EXISTS sp_UpdateInventarioTienda$$
CREATE PROCEDURE sp_UpdateInventarioTienda(
    IN p_id_inventario INT,
    IN p_id_tienda INT,
    IN p_id_prenda INT,
    IN p_id_talla INT,
    IN p_id_color INT,
    IN p_cantidad INT,
    IN p_ubicacion_tienda VARCHAR(100),
    IN p_precio_actual DECIMAL(12,2),
    IN p_fecha_reposicion DATE
)
BEGIN
    UPDATE inventario_tienda
    SET id_tienda = p_id_tienda,
        id_prenda = p_id_prenda,
        id_talla = p_id_talla,
        id_color = p_id_color,
        cantidad = p_cantidad,
        ubicacion_tienda = p_ubicacion_tienda,
        precio_actual = p_precio_actual,
        fecha_reposicion = p_fecha_reposicion
    WHERE id_inventario = p_id_inventario;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteInventarioTienda$$
CREATE PROCEDURE sp_DeleteInventarioTienda(IN p_id_inventario INT)
BEGIN
    DELETE FROM inventario_tienda
    WHERE id_inventario = p_id_inventario;
END$$

-- 18. TABLA: ventas
DROP PROCEDURE IF EXISTS sp_GetAllVenta$$
CREATE PROCEDURE sp_GetAllVenta()
BEGIN
    SELECT id_venta, numero_transaccion, fecha_hora, id_tienda, id_cliente, vendedor, forma_pago, total, comprobante
    FROM ventas
    ORDER BY id_venta DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetVentaById$$
CREATE PROCEDURE sp_GetVentaById(IN p_id_venta INT)
BEGIN
    SELECT id_venta, numero_transaccion, fecha_hora, id_tienda, id_cliente, vendedor, forma_pago, total, comprobante
    FROM ventas
    WHERE id_venta = p_id_venta;
END$$

DROP PROCEDURE IF EXISTS sp_InsertVenta$$
CREATE PROCEDURE sp_InsertVenta(
    IN p_numero_transaccion VARCHAR(30),
    IN p_fecha_hora DATETIME,
    IN p_id_tienda INT,
    IN p_id_cliente INT,
    IN p_vendedor VARCHAR(100),
    IN p_forma_pago VARCHAR(50),
    IN p_total DECIMAL(12,2),
    IN p_comprobante VARCHAR(50)
)
BEGIN
    INSERT INTO ventas (numero_transaccion, fecha_hora, id_tienda, id_cliente, vendedor, forma_pago, total, comprobante)
    VALUES (p_numero_transaccion, p_fecha_hora, p_id_tienda, p_id_cliente, p_vendedor, p_forma_pago, p_total, p_comprobante);
END$$

DROP PROCEDURE IF EXISTS sp_UpdateVenta$$
CREATE PROCEDURE sp_UpdateVenta(
    IN p_id_venta INT,
    IN p_numero_transaccion VARCHAR(30),
    IN p_fecha_hora DATETIME,
    IN p_id_tienda INT,
    IN p_id_cliente INT,
    IN p_vendedor VARCHAR(100),
    IN p_forma_pago VARCHAR(50),
    IN p_total DECIMAL(12,2),
    IN p_comprobante VARCHAR(50)
)
BEGIN
    UPDATE ventas
    SET numero_transaccion = p_numero_transaccion,
        fecha_hora = p_fecha_hora,
        id_tienda = p_id_tienda,
        id_cliente = p_id_cliente,
        vendedor = p_vendedor,
        forma_pago = p_forma_pago,
        total = p_total,
        comprobante = p_comprobante
    WHERE id_venta = p_id_venta;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteVenta$$
CREATE PROCEDURE sp_DeleteVenta(IN p_id_venta INT)
BEGIN
    DELETE FROM ventas
    WHERE id_venta = p_id_venta;
END$$

-- 19. TABLA: detalle_venta
DROP PROCEDURE IF EXISTS sp_GetAllDetalleVenta$$
CREATE PROCEDURE sp_GetAllDetalleVenta()
BEGIN
    SELECT id_detalle_venta, id_venta, id_prenda, id_talla, id_color, cantidad, precio_unitario, descuento
    FROM detalle_venta
    ORDER BY id_detalle_venta DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetDetalleVentaById$$
CREATE PROCEDURE sp_GetDetalleVentaById(IN p_id_detalle_venta INT)
BEGIN
    SELECT id_detalle_venta, id_venta, id_prenda, id_talla, id_color, cantidad, precio_unitario, descuento
    FROM detalle_venta
    WHERE id_detalle_venta = p_id_detalle_venta;
END$$

DROP PROCEDURE IF EXISTS sp_InsertDetalleVenta$$
CREATE PROCEDURE sp_InsertDetalleVenta(
    IN p_id_venta INT,
    IN p_id_prenda INT,
    IN p_id_talla INT,
    IN p_id_color INT,
    IN p_cantidad INT,
    IN p_precio_unitario DECIMAL(12,2),
    IN p_descuento DECIMAL(10,2)
)
BEGIN
    INSERT INTO detalle_venta (id_venta, id_prenda, id_talla, id_color, cantidad, precio_unitario, descuento)
    VALUES (p_id_venta, p_id_prenda, p_id_talla, p_id_color, p_cantidad, p_precio_unitario, p_descuento);
END$$

DROP PROCEDURE IF EXISTS sp_UpdateDetalleVenta$$
CREATE PROCEDURE sp_UpdateDetalleVenta(
    IN p_id_detalle_venta INT,
    IN p_id_venta INT,
    IN p_id_prenda INT,
    IN p_id_talla INT,
    IN p_id_color INT,
    IN p_cantidad INT,
    IN p_precio_unitario DECIMAL(12,2),
    IN p_descuento DECIMAL(10,2)
)
BEGIN
    UPDATE detalle_venta
    SET id_venta = p_id_venta,
        id_prenda = p_id_prenda,
        id_talla = p_id_talla,
        id_color = p_id_color,
        cantidad = p_cantidad,
        precio_unitario = p_precio_unitario,
        descuento = p_descuento
    WHERE id_detalle_venta = p_id_detalle_venta;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteDetalleVenta$$
CREATE PROCEDURE sp_DeleteDetalleVenta(IN p_id_detalle_venta INT)
BEGIN
    DELETE FROM detalle_venta
    WHERE id_detalle_venta = p_id_detalle_venta;
END$$

-- 20. TABLA: MaterialesAuditoria
DROP PROCEDURE IF EXISTS sp_GetAllMaterialesAuditoria$$
CREATE PROCEDURE sp_GetAllMaterialesAuditoria()
BEGIN
    SELECT AuditoriaID, MaterialID, Accion, ValorAnterior, ValorNuevo, Usuario, FechaHora
    FROM MaterialesAuditoria
    ORDER BY AuditoriaID DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetMaterialesAuditoriaById$$
CREATE PROCEDURE sp_GetMaterialesAuditoriaById(IN p_AuditoriaID INT)
BEGIN
    SELECT AuditoriaID, MaterialID, Accion, ValorAnterior, ValorNuevo, Usuario, FechaHora
    FROM MaterialesAuditoria
    WHERE AuditoriaID = p_AuditoriaID;
END$$

DROP PROCEDURE IF EXISTS sp_InsertMaterialesAuditoria$$
CREATE PROCEDURE sp_InsertMaterialesAuditoria(
    IN p_MaterialID INT,
    IN p_Accion VARCHAR(20),
    IN p_ValorAnterior VARCHAR(255),
    IN p_ValorNuevo VARCHAR(255),
    IN p_Usuario VARCHAR(50),
    IN p_FechaHora DATETIME
)
BEGIN
    INSERT INTO MaterialesAuditoria (MaterialID, Accion, ValorAnterior, ValorNuevo, Usuario, FechaHora)
    VALUES (p_MaterialID, p_Accion, p_ValorAnterior, p_ValorNuevo, p_Usuario, p_FechaHora);
END$$

DROP PROCEDURE IF EXISTS sp_UpdateMaterialesAuditoria$$
CREATE PROCEDURE sp_UpdateMaterialesAuditoria(
    IN p_AuditoriaID INT,
    IN p_MaterialID INT,
    IN p_Accion VARCHAR(20),
    IN p_ValorAnterior VARCHAR(255),
    IN p_ValorNuevo VARCHAR(255),
    IN p_Usuario VARCHAR(50),
    IN p_FechaHora DATETIME
)
BEGIN
    UPDATE MaterialesAuditoria
    SET MaterialID = p_MaterialID,
        Accion = p_Accion,
        ValorAnterior = p_ValorAnterior,
        ValorNuevo = p_ValorNuevo,
        Usuario = p_Usuario,
        FechaHora = p_FechaHora
    WHERE AuditoriaID = p_AuditoriaID;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteMaterialesAuditoria$$
CREATE PROCEDURE sp_DeleteMaterialesAuditoria(IN p_AuditoriaID INT)
BEGIN
    DELETE FROM MaterialesAuditoria
    WHERE AuditoriaID = p_AuditoriaID;
END$$

-- 21. TABLA: Factura
DROP PROCEDURE IF EXISTS sp_GetAllFactura$$
CREATE PROCEDURE sp_GetAllFactura()
BEGIN
    SELECT FacturaID, NumeroFactura, FechaFactura, ClienteID, OrdenID, Subtotal, IVA, Total, MetodoPago, EstadoFactura, Observaciones
    FROM Factura
    ORDER BY FacturaID DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetFacturaById$$
CREATE PROCEDURE sp_GetFacturaById(IN p_FacturaID INT)
BEGIN
    SELECT FacturaID, NumeroFactura, FechaFactura, ClienteID, OrdenID, Subtotal, IVA, Total, MetodoPago, EstadoFactura, Observaciones
    FROM Factura
    WHERE FacturaID = p_FacturaID;
END$$

DROP PROCEDURE IF EXISTS sp_InsertFactura$$
CREATE PROCEDURE sp_InsertFactura(
    IN p_NumeroFactura VARCHAR(30),
    IN p_FechaFactura DATETIME,
    IN p_ClienteID INT,
    IN p_OrdenID INT,
    IN p_Subtotal DECIMAL(12,2),
    IN p_IVA DECIMAL(12,2),
    IN p_Total DECIMAL(12,2),
    IN p_MetodoPago VARCHAR(50),
    IN p_EstadoFactura VARCHAR(30),
    IN p_Observaciones TEXT
)
BEGIN
    INSERT INTO Factura (NumeroFactura, FechaFactura, ClienteID, OrdenID, Subtotal, IVA, Total, MetodoPago, EstadoFactura, Observaciones)
    VALUES (p_NumeroFactura, p_FechaFactura, p_ClienteID, p_OrdenID, p_Subtotal, p_IVA, p_Total, p_MetodoPago, p_EstadoFactura, p_Observaciones);
END$$

DROP PROCEDURE IF EXISTS sp_UpdateFactura$$
CREATE PROCEDURE sp_UpdateFactura(
    IN p_FacturaID INT,
    IN p_NumeroFactura VARCHAR(30),
    IN p_FechaFactura DATETIME,
    IN p_ClienteID INT,
    IN p_OrdenID INT,
    IN p_Subtotal DECIMAL(12,2),
    IN p_IVA DECIMAL(12,2),
    IN p_Total DECIMAL(12,2),
    IN p_MetodoPago VARCHAR(50),
    IN p_EstadoFactura VARCHAR(30),
    IN p_Observaciones TEXT
)
BEGIN
    UPDATE Factura
    SET NumeroFactura = p_NumeroFactura,
        FechaFactura = p_FechaFactura,
        ClienteID = p_ClienteID,
        OrdenID = p_OrdenID,
        Subtotal = p_Subtotal,
        IVA = p_IVA,
        Total = p_Total,
        MetodoPago = p_MetodoPago,
        EstadoFactura = p_EstadoFactura,
        Observaciones = p_Observaciones
    WHERE FacturaID = p_FacturaID;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteFactura$$
CREATE PROCEDURE sp_DeleteFactura(IN p_FacturaID INT)
BEGIN
    DELETE FROM Factura
    WHERE FacturaID = p_FacturaID;
END$$

-- 22. TABLA: Reportes
DROP PROCEDURE IF EXISTS sp_GetAllReporte$$
CREATE PROCEDURE sp_GetAllReporte()
BEGIN
    SELECT ReporteID, NombreReporte, TipoReporte, Formato, FechaGeneracion, UsuarioGenerador, RutaArchivo, Observaciones
    FROM Reportes
    ORDER BY ReporteID DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetReporteById$$
CREATE PROCEDURE sp_GetReporteById(IN p_ReporteID INT)
BEGIN
    SELECT ReporteID, NombreReporte, TipoReporte, Formato, FechaGeneracion, UsuarioGenerador, RutaArchivo, Observaciones
    FROM Reportes
    WHERE ReporteID = p_ReporteID;
END$$

DROP PROCEDURE IF EXISTS sp_InsertReporte$$
CREATE PROCEDURE sp_InsertReporte(
    IN p_NombreReporte VARCHAR(150),
    IN p_TipoReporte VARCHAR(30),
    IN p_Formato VARCHAR(10),
    IN p_UsuarioGenerador VARCHAR(100),
    IN p_RutaArchivo VARCHAR(500),
    IN p_Observaciones TEXT
)
BEGIN
    INSERT INTO Reportes (NombreReporte, TipoReporte, Formato, UsuarioGenerador, RutaArchivo, Observaciones)
    VALUES (p_NombreReporte, p_TipoReporte, p_Formato, p_UsuarioGenerador, p_RutaArchivo, p_Observaciones);
END$$

DROP PROCEDURE IF EXISTS sp_UpdateReporte$$
CREATE PROCEDURE sp_UpdateReporte(
    IN p_ReporteID INT,
    IN p_NombreReporte VARCHAR(150),
    IN p_TipoReporte VARCHAR(30),
    IN p_Formato VARCHAR(10),
    IN p_UsuarioGenerador VARCHAR(100),
    IN p_RutaArchivo VARCHAR(500),
    IN p_Observaciones TEXT
)
BEGIN
    UPDATE Reportes
    SET NombreReporte = p_NombreReporte,
        TipoReporte = p_TipoReporte,
        Formato = p_Formato,
        UsuarioGenerador = p_UsuarioGenerador,
        RutaArchivo = p_RutaArchivo,
        Observaciones = p_Observaciones
    WHERE ReporteID = p_ReporteID;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteReporte$$
CREATE PROCEDURE sp_DeleteReporte(IN p_ReporteID INT)
BEGIN
    DELETE FROM Reportes
    WHERE ReporteID = p_ReporteID;
END$$

-- 23. TABLA: Assets
DROP PROCEDURE IF EXISTS sp_GetAllAsset$$
CREATE PROCEDURE sp_GetAllAsset()
BEGIN
    SELECT AssetID, NombreArchivo, TipoArchivo, Categoria, RutaArchivo, TamanoKB, FechaCarga, Descripcion, Estado
    FROM Assets
    ORDER BY AssetID DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetAssetById$$
CREATE PROCEDURE sp_GetAssetById(IN p_AssetID INT)
BEGIN
    SELECT AssetID, NombreArchivo, TipoArchivo, Categoria, RutaArchivo, TamanoKB, FechaCarga, Descripcion, Estado
    FROM Assets
    WHERE AssetID = p_AssetID;
END$$

DROP PROCEDURE IF EXISTS sp_InsertAsset$$
CREATE PROCEDURE sp_InsertAsset(
    IN p_NombreArchivo VARCHAR(255),
    IN p_TipoArchivo VARCHAR(50),
    IN p_Categoria VARCHAR(30),
    IN p_RutaArchivo VARCHAR(500),
    IN p_TamanoKB DECIMAL(10,2),
    IN p_Descripcion TEXT,
    IN p_Estado VARCHAR(20)
)
BEGIN
    INSERT INTO Assets (NombreArchivo, TipoArchivo, Categoria, RutaArchivo, TamanoKB, Descripcion, Estado)
    VALUES (p_NombreArchivo, p_TipoArchivo, p_Categoria, p_RutaArchivo, p_TamanoKB, p_Descripcion, p_Estado);
END$$

DROP PROCEDURE IF EXISTS sp_UpdateAsset$$
CREATE PROCEDURE sp_UpdateAsset(
    IN p_AssetID INT,
    IN p_NombreArchivo VARCHAR(255),
    IN p_TipoArchivo VARCHAR(50),
    IN p_Categoria VARCHAR(30),
    IN p_RutaArchivo VARCHAR(500),
    IN p_TamanoKB DECIMAL(10,2),
    IN p_Descripcion TEXT,
    IN p_Estado VARCHAR(20)
)
BEGIN
    UPDATE Assets
    SET NombreArchivo = p_NombreArchivo,
        TipoArchivo = p_TipoArchivo,
        Categoria = p_Categoria,
        RutaArchivo = p_RutaArchivo,
        TamanoKB = p_TamanoKB,
        Descripcion = p_Descripcion,
        Estado = p_Estado
    WHERE AssetID = p_AssetID;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteAsset$$
CREATE PROCEDURE sp_DeleteAsset(IN p_AssetID INT)
BEGIN
    DELETE FROM Assets
    WHERE AssetID = p_AssetID;
END$$

-- 24. TABLA: AssetsPrenda
DROP PROCEDURE IF EXISTS sp_GetAllAssetsPrenda$$
CREATE PROCEDURE sp_GetAllAssetsPrenda()
BEGIN
    SELECT AssetPrendaID, AssetID, PrendaID
    FROM AssetsPrenda
    ORDER BY AssetPrendaID DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetAssetsPrendaById$$
CREATE PROCEDURE sp_GetAssetsPrendaById(IN p_AssetPrendaID INT)
BEGIN
    SELECT AssetPrendaID, AssetID, PrendaID
    FROM AssetsPrenda
    WHERE AssetPrendaID = p_AssetPrendaID;
END$$

DROP PROCEDURE IF EXISTS sp_InsertAssetsPrenda$$
CREATE PROCEDURE sp_InsertAssetsPrenda(
    IN p_AssetID INT,
    IN p_PrendaID INT
)
BEGIN
    INSERT INTO AssetsPrenda (AssetID, PrendaID)
    VALUES (p_AssetID, p_PrendaID);
END$$

DROP PROCEDURE IF EXISTS sp_UpdateAssetsPrenda$$
CREATE PROCEDURE sp_UpdateAssetsPrenda(
    IN p_AssetPrendaID INT,
    IN p_AssetID INT,
    IN p_PrendaID INT
)
BEGIN
    UPDATE AssetsPrenda
    SET AssetID = p_AssetID,
        PrendaID = p_PrendaID
    WHERE AssetPrendaID = p_AssetPrendaID;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteAssetsPrenda$$
CREATE PROCEDURE sp_DeleteAssetsPrenda(IN p_AssetPrendaID INT)
BEGIN
    DELETE FROM AssetsPrenda
    WHERE AssetPrendaID = p_AssetPrendaID;
END$$

-- 25. TABLA: HistorialReportes
DROP PROCEDURE IF EXISTS sp_GetAllHistorialReporte$$
CREATE PROCEDURE sp_GetAllHistorialReporte()
BEGIN
    SELECT HistorialID, ReporteID, FechaConsulta, Usuario
    FROM HistorialReportes
    ORDER BY HistorialID DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetHistorialReporteById$$
CREATE PROCEDURE sp_GetHistorialReporteById(IN p_HistorialID INT)
BEGIN
    SELECT HistorialID, ReporteID, FechaConsulta, Usuario
    FROM HistorialReportes
    WHERE HistorialID = p_HistorialID;
END$$

DROP PROCEDURE IF EXISTS sp_InsertHistorialReporte$$
CREATE PROCEDURE sp_InsertHistorialReporte(
    IN p_ReporteID INT,
    IN p_Usuario VARCHAR(100)
)
BEGIN
    INSERT INTO HistorialReportes (ReporteID, Usuario)
    VALUES (p_ReporteID, p_Usuario);
END$$

DROP PROCEDURE IF EXISTS sp_UpdateHistorialReporte$$
CREATE PROCEDURE sp_UpdateHistorialReporte(
    IN p_HistorialID INT,
    IN p_ReporteID INT,
    IN p_Usuario VARCHAR(100)
)
BEGIN
    UPDATE HistorialReportes
    SET ReporteID = p_ReporteID,
        Usuario = p_Usuario
    WHERE HistorialID = p_HistorialID;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteHistorialReporte$$
CREATE PROCEDURE sp_DeleteHistorialReporte(IN p_HistorialID INT)
BEGIN
    DELETE FROM HistorialReportes
    WHERE HistorialID = p_HistorialID;
END$$

DELIMITER ;
SHOW PROCEDURE STATUS WHERE Db = 'DBventasRopaNathala';

-- =========================================================================
-- ACTUALIZACIÓN DE BASE DE DATOS - DBventasRopaNathala
-- 1. Tabla despachos + columna estado en detalle_venta
-- 2. Procedimientos almacenados para despachos (y detalle_venta con estado)
-- 3. Inserción de 10 registros en despachos
-- =========================================================================
USE DBventasRopaNathala;

-- -------------------------------------------------------------------------
-- 1. CREACIÓN DE LA TABLA DESPACHOS
-- -------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS despachos (
    id_despacho INT AUTO_INCREMENT PRIMARY KEY,
    id_cliente INT NOT NULL,
    id_orden INT NOT NULL,
    id_venta INT NULL,
    direccion VARCHAR(200) NOT NULL,
    pais VARCHAR(100) NOT NULL DEFAULT 'Colombia',
    departamento VARCHAR(100) NOT NULL,
    ciudad VARCHAR(100) NOT NULL,
    observacion TEXT,
    telefono VARCHAR(30) NOT NULL,
    estado_despacho VARCHAR(40) NOT NULL DEFAULT 'Pendiente',
    fecha_despacho DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_despacho_cliente FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente),
    CONSTRAINT fk_despacho_orden FOREIGN KEY (id_orden) REFERENCES ordenes_produccion(id_orden),
    CONSTRAINT fk_despacho_venta FOREIGN KEY (id_venta) REFERENCES ventas(id_venta) ON DELETE SET NULL
);

-- Agregar columna estado en detalle_venta si aún no existe
SET @col_exists := (
    SELECT COUNT(*)
    FROM INFORMATION_SCHEMA.COLUMNS
    WHERE TABLE_SCHEMA = 'DBventasRopaNathala'
      AND TABLE_NAME = 'detalle_venta'
      AND COLUMN_NAME = 'estado'
);
SET @sql_alter_dv := IF(
    @col_exists = 0,
    "ALTER TABLE detalle_venta ADD COLUMN estado VARCHAR(30) NOT NULL DEFAULT 'pendiente de pago';",
    "SELECT 'Columna estado ya existe en detalle_venta';"
);
PREPARE stmt_dv FROM @sql_alter_dv;
EXECUTE stmt_dv;
DEALLOCATE PREPARE stmt_dv;

-- -------------------------------------------------------------------------
-- 2. PROCEDIMIENTOS ALMACENADOS PARA DESPACHOS (Y DETALLE_VENTA ACTUALIZADO)
-- -------------------------------------------------------------------------
DELIMITER $$

DROP PROCEDURE IF EXISTS sp_GetAllDespacho$$
CREATE PROCEDURE sp_GetAllDespacho()
BEGIN
    SELECT
        d.id_despacho,
        d.id_cliente,
        c.nombre AS nombre_cliente,
        c.documento AS documento_cliente,
        d.id_orden,
        op.numero_orden,
        d.id_venta,
        d.direccion,
        d.pais,
        d.departamento,
        d.ciudad,
        d.observacion,
        d.telefono,
        d.estado_despacho,
        d.fecha_despacho
    FROM despachos d
    LEFT JOIN clientes c ON d.id_cliente = c.id_cliente
    LEFT JOIN ordenes_produccion op ON d.id_orden = op.id_orden
    ORDER BY d.id_despacho DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetDespachoById$$
CREATE PROCEDURE sp_GetDespachoById(IN p_id_despacho INT)
BEGIN
    SELECT
        d.id_despacho,
        d.id_cliente,
        c.nombre AS nombre_cliente,
        c.documento AS documento_cliente,
        d.id_orden,
        op.numero_orden,
        d.id_venta,
        d.direccion,
        d.pais,
        d.departamento,
        d.ciudad,
        d.observacion,
        d.telefono,
        d.estado_despacho,
        d.fecha_despacho
    FROM despachos d
    LEFT JOIN clientes c ON d.id_cliente = c.id_cliente
    LEFT JOIN ordenes_produccion op ON d.id_orden = op.id_orden
    WHERE d.id_despacho = p_id_despacho;
END$$

DROP PROCEDURE IF EXISTS sp_InsertDespacho$$
CREATE PROCEDURE sp_InsertDespacho(
    IN p_id_cliente INT,
    IN p_id_orden INT,
    IN p_id_venta INT,
    IN p_direccion VARCHAR(200),
    IN p_pais VARCHAR(100),
    IN p_departamento VARCHAR(100),
    IN p_ciudad VARCHAR(100),
    IN p_observacion TEXT,
    IN p_telefono VARCHAR(30),
    IN p_estado_despacho VARCHAR(40),
    IN p_fecha_despacho DATETIME
)
BEGIN
    INSERT INTO despachos (
        id_cliente, id_orden, id_venta, direccion, pais, departamento, ciudad,
        observacion, telefono, estado_despacho, fecha_despacho
    )
    VALUES (
        p_id_cliente, p_id_orden, p_id_venta, p_direccion,
        IFNULL(NULLIF(p_pais, ''), 'Colombia'),
        p_departamento, p_ciudad, p_observacion, p_telefono,
        IFNULL(NULLIF(p_estado_despacho, ''), 'Pendiente'),
        IFNULL(p_fecha_despacho, NOW())
    );
END$$

DROP PROCEDURE IF EXISTS sp_UpdateDespacho$$
CREATE PROCEDURE sp_UpdateDespacho(
    IN p_id_despacho INT,
    IN p_id_cliente INT,
    IN p_id_orden INT,
    IN p_id_venta INT,
    IN p_direccion VARCHAR(200),
    IN p_pais VARCHAR(100),
    IN p_departamento VARCHAR(100),
    IN p_ciudad VARCHAR(100),
    IN p_observacion TEXT,
    IN p_telefono VARCHAR(30),
    IN p_estado_despacho VARCHAR(40),
    IN p_fecha_despacho DATETIME
)
BEGIN
    UPDATE despachos
    SET id_cliente = p_id_cliente,
        id_orden = p_id_orden,
        id_venta = p_id_venta,
        direccion = p_direccion,
        pais = p_pais,
        departamento = p_departamento,
        ciudad = p_ciudad,
        observacion = p_observacion,
        telefono = p_telefono,
        estado_despacho = p_estado_despacho,
        fecha_despacho = IFNULL(p_fecha_despacho, fecha_despacho)
    WHERE id_despacho = p_id_despacho;
END$$

DROP PROCEDURE IF EXISTS sp_DeleteDespacho$$
CREATE PROCEDURE sp_DeleteDespacho(IN p_id_despacho INT)
BEGIN
    DELETE FROM despachos WHERE id_despacho = p_id_despacho;
END$$

DROP PROCEDURE IF EXISTS sp_GetAllDetalleVenta$$
CREATE PROCEDURE sp_GetAllDetalleVenta()
BEGIN
    SELECT id_detalle_venta, id_venta, id_prenda, id_talla, id_color, cantidad, precio_unitario, descuento, estado
    FROM detalle_venta
    ORDER BY id_detalle_venta DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetDetalleVentaById$$
CREATE PROCEDURE sp_GetDetalleVentaById(IN p_id_detalle_venta INT)
BEGIN
    SELECT id_detalle_venta, id_venta, id_prenda, id_talla, id_color, cantidad, precio_unitario, descuento, estado
    FROM detalle_venta
    WHERE id_detalle_venta = p_id_detalle_venta;
END$$

DROP PROCEDURE IF EXISTS sp_InsertDetalleVenta$$
CREATE PROCEDURE sp_InsertDetalleVenta(
    IN p_id_venta INT,
    IN p_id_prenda INT,
    IN p_id_talla INT,
    IN p_id_color INT,
    IN p_cantidad INT,
    IN p_precio_unitario DECIMAL(12,2),
    IN p_descuento DECIMAL(10,2),
    IN p_estado VARCHAR(30)
)
BEGIN
    INSERT INTO detalle_venta (id_venta, id_prenda, id_talla, id_color, cantidad, precio_unitario, descuento, estado)
    VALUES (p_id_venta, p_id_prenda, p_id_talla, p_id_color, p_cantidad, p_precio_unitario, p_descuento, IFNULL(NULLIF(p_estado, ''), 'pendiente de pago'));
END$$

DROP PROCEDURE IF EXISTS sp_UpdateDetalleVenta$$
CREATE PROCEDURE sp_UpdateDetalleVenta(
    IN p_id_detalle_venta INT,
    IN p_id_venta INT,
    IN p_id_prenda INT,
    IN p_id_talla INT,
    IN p_id_color INT,
    IN p_cantidad INT,
    IN p_precio_unitario DECIMAL(12,2),
    IN p_descuento DECIMAL(10,2),
    IN p_estado VARCHAR(30)
)
BEGIN
    UPDATE detalle_venta
    SET id_venta = p_id_venta,
        id_prenda = p_id_prenda,
        id_talla = p_id_talla,
        id_color = p_id_color,
        cantidad = p_cantidad,
        precio_unitario = p_precio_unitario,
        descuento = p_descuento,
        estado = IFNULL(NULLIF(p_estado, ''), 'pendiente de pago')
    WHERE id_detalle_venta = p_id_detalle_venta;
END$$

DELIMITER ;

-- -------------------------------------------------------------------------
-- 3. SCRIPT INSERT DE 10 REGISTROS EN LA TABLA DESPACHOS
-- -------------------------------------------------------------------------
INSERT INTO despachos (id_cliente, id_orden, id_venta, direccion, pais, departamento, ciudad, observacion, telefono, estado_despacho, fecha_despacho) VALUES
(1, 1, 1, 'Cra 43A # 14-27 Apto 502, El Poblado', 'Colombia', 'Antioquia', 'Medellín', 'Entregar en portería con autorización del cliente', '3001112233', 'Entregado', '2025-07-02 10:30:00'),
(2, 2, 2, 'Calle 37 Sur # 41-18, Barrio Mesa', 'Colombia', 'Antioquia', 'Envigado', 'Llamar 15 minutos antes de llegar', '3002223344', 'En tránsito', '2025-07-02 14:15:00'),
(3, 3, 3, 'Av. El Dorado # 68C-61 Torre 2', 'Colombia', 'Cundinamarca', 'Bogotá', 'Horario de recepción de 8:00 am a 5:00 pm', '3013334455', 'Entregado', '2025-07-03 09:45:00'),
(4, 4, 4, 'Calle 50 # 52-10, Centro', 'Colombia', 'Antioquia', 'Itagüí', 'Local comercial esquina, preguntar por encargado', '3024445566', 'Preparando', '2025-07-03 16:20:00'),
(5, 5, 5, 'Cra 54 # 72-80, El Prado', 'Colombia', 'Atlántico', 'Barranquilla', 'Empaque especial para regalo incluido', '3045556677', 'Pendiente', '2025-07-04 11:00:00'),
(6, 6, 6, 'Av. Sexta Norte # 28N-45', 'Colombia', 'Valle del Cauca', 'Cali', 'Entregar únicamente al titular de la factura', '3056667788', 'En tránsito', '2025-07-04 15:10:00'),
(7, 7, 7, 'Diag. 51 # 32-90, Niquía', 'Colombia', 'Antioquia', 'Bello', 'Unidad residencial Torre 4 Apto 1103', '3107778899', 'Entregado', '2025-07-05 10:05:00'),
(8, 8, 8, 'Calle 34 # 24-15, Cañaveral', 'Colombia', 'Santander', 'Floridablanca', 'Dejar en recepción si no se encuentra en casa', '3118889900', 'Pendiente', '2025-07-05 13:40:00'),
(9, 9, 9, 'Cra 7 # 19-30, Centro', 'Colombia', 'Risaralda', 'Pereira', 'Verificar estado del sello de seguridad al recibir', '3129990011', 'Preparando', '2025-07-06 09:25:00'),
(10, 10, 10, 'Calle 10 # 4-22, Bocagrande', 'Colombia', 'Bolívar', 'Cartagena', 'Entrega urgente antes del mediodía', '3130001122', 'Pendiente', '2025-07-06 17:00:00');
