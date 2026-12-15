-- =========================================================================
-- SCRIPT DE ACTUALIZACIÓN DE TABLAS Y PROCEDIMIENTOS ALMACENADOS
-- Base de datos: DBventasRopaNathala
-- Modificaciones incluidas:
--   1. Tabla `despachos`: columnas `numero_guia` y `empresa_transportadora`
--   2. Tabla `prendas`: columna `imagen_ruta` (y `prendas_imagenes` opcional)
--   3. Procedimientos almacenados de `despachos`:
--      - sp_GetAllDespacho
--      - sp_GetDespachoById
--      - sp_InsertDespacho
--      - sp_UpdateDespacho
--   4. Procedimientos almacenados de `prendas` (compatibles con `prendas_model.py`
--      y con soporte para `imagen_ruta` en `sp_InsertPrendaImagen` / `sp_UpdatePrendaImagen`):
--      - sp_GetAllPrenda
--      - sp_GetPrendaById
--      - sp_InsertPrenda
--      - sp_UpdatePrenda
--      - sp_InsertPrendaImagen
--      - sp_UpdatePrendaImagen
-- =========================================================================

USE DBventasRopaNathala;

-- -------------------------------------------------------------------------
-- 1. ACTUALIZACIÓN DE TABLA `despachos`
-- -------------------------------------------------------------------------
SET @col_guia := (
    SELECT COUNT(*)
    FROM INFORMATION_SCHEMA.COLUMNS
    WHERE TABLE_SCHEMA = 'DBventasRopaNathala'
      AND TABLE_NAME = 'despachos'
      AND COLUMN_NAME = 'numero_guia'
);
SET @sql_add_guia := IF(
    @col_guia = 0,
    'ALTER TABLE despachos ADD COLUMN numero_guia VARCHAR(80) NULL AFTER telefono;',
    'SELECT ''Columna numero_guia ya existe en despachos'';'
);
PREPARE stmt_add_guia FROM @sql_add_guia;
EXECUTE stmt_add_guia;
DEALLOCATE PREPARE stmt_add_guia;

SET @col_transp := (
    SELECT COUNT(*)
    FROM INFORMATION_SCHEMA.COLUMNS
    WHERE TABLE_SCHEMA = 'DBventasRopaNathala'
      AND TABLE_NAME = 'despachos'
      AND COLUMN_NAME = 'empresa_transportadora'
);
SET @sql_add_transp := IF(
    @col_transp = 0,
    'ALTER TABLE despachos ADD COLUMN empresa_transportadora VARCHAR(100) NULL AFTER numero_guia;',
    'SELECT ''Columna empresa_transportadora ya existe en despachos'';'
);
PREPARE stmt_add_transp FROM @sql_add_transp;
EXECUTE stmt_add_transp;
DEALLOCATE PREPARE stmt_add_transp;

-- -------------------------------------------------------------------------
-- 2. ACTUALIZACIÓN DE TABLA `prendas`
-- -------------------------------------------------------------------------
SET @col_img_prenda := (
    SELECT COUNT(*)
    FROM INFORMATION_SCHEMA.COLUMNS
    WHERE TABLE_SCHEMA = 'DBventasRopaNathala'
      AND TABLE_NAME = 'prendas'
      AND COLUMN_NAME = 'imagen_ruta'
);
SET @sql_add_img_prenda := IF(
    @col_img_prenda = 0,
    'ALTER TABLE prendas ADD COLUMN imagen_ruta VARCHAR(255) NULL AFTER id_disenador;',
    'SELECT ''Columna imagen_ruta ya existe en prendas'';'
);
PREPARE stmt_add_img_prenda FROM @sql_add_img_prenda;
EXECUTE stmt_add_img_prenda;
DEALLOCATE PREPARE stmt_add_img_prenda;

-- -------------------------------------------------------------------------
-- 3. PROCEDIMIENTOS ALMACENADOS DE `despachos`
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
        d.numero_guia,
        d.empresa_transportadora,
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
        d.numero_guia,
        d.empresa_transportadora,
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
    IN p_numero_guia VARCHAR(80),
    IN p_empresa_transportadora VARCHAR(100),
    IN p_estado_despacho VARCHAR(40),
    IN p_fecha_despacho DATETIME
)
BEGIN
    INSERT INTO despachos (
        id_cliente,
        id_orden,
        id_venta,
        direccion,
        pais,
        departamento,
        ciudad,
        observacion,
        telefono,
        numero_guia,
        empresa_transportadora,
        estado_despacho,
        fecha_despacho
    )
    VALUES (
        p_id_cliente,
        p_id_orden,
        p_id_venta,
        p_direccion,
        IFNULL(NULLIF(p_pais, ''), 'Colombia'),
        p_departamento,
        p_ciudad,
        p_observacion,
        p_telefono,
        NULLIF(TRIM(p_numero_guia), ''),
        NULLIF(TRIM(p_empresa_transportadora), ''),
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
    IN p_numero_guia VARCHAR(80),
    IN p_empresa_transportadora VARCHAR(100),
    IN p_estado_despacho VARCHAR(40),
    IN p_fecha_despacho DATETIME
)
BEGIN
    UPDATE despachos
    SET id_cliente = p_id_cliente,
        id_orden = p_id_orden,
        id_venta = p_id_venta,
        direccion = p_direccion,
        pais = IFNULL(NULLIF(p_pais, ''), pais),
        departamento = p_departamento,
        ciudad = p_ciudad,
        observacion = p_observacion,
        telefono = p_telefono,
        numero_guia = NULLIF(TRIM(p_numero_guia), ''),
        empresa_transportadora = NULLIF(TRIM(p_empresa_transportadora), ''),
        estado_despacho = IFNULL(NULLIF(p_estado_despacho, ''), estado_despacho),
        fecha_despacho = IFNULL(p_fecha_despacho, fecha_despacho)
    WHERE id_despacho = p_id_despacho;
END$$

-- -------------------------------------------------------------------------
-- 4. PROCEDIMIENTOS ALMACENADOS DE `prendas`
-- -------------------------------------------------------------------------
DROP PROCEDURE IF EXISTS sp_GetAllPrenda$$
CREATE PROCEDURE sp_GetAllPrenda()
BEGIN
    SELECT
        id_prenda,
        codigo,
        nombre,
        categoria,
        linea,
        temporada,
        descripcion,
        precio_venta,
        id_disenador,
        imagen_ruta
    FROM prendas
    ORDER BY id_prenda DESC;
END$$

DROP PROCEDURE IF EXISTS sp_GetPrendaById$$
CREATE PROCEDURE sp_GetPrendaById(IN p_id_prenda INT)
BEGIN
    SELECT
        id_prenda,
        codigo,
        nombre,
        categoria,
        linea,
        temporada,
        descripcion,
        precio_venta,
        id_disenador,
        imagen_ruta
    FROM prendas
    WHERE id_prenda = p_id_prenda;
END$$

DROP PROCEDURE IF EXISTS sp_InsertPrenda$$
CREATE PROCEDURE sp_InsertPrenda(
    IN p_codigo VARCHAR(50),
    IN p_nombre VARCHAR(120),
    IN p_categoria VARCHAR(80),
    IN p_linea VARCHAR(80),
    IN p_temporada VARCHAR(80),
    IN p_descripcion TEXT,
    IN p_precio_venta DECIMAL(12,2),
    IN p_id_disenador INT
)
BEGIN
    INSERT INTO prendas (
        codigo,
        nombre,
        categoria,
        linea,
        temporada,
        descripcion,
        precio_venta,
        id_disenador
    )
    VALUES (
        p_codigo,
        p_nombre,
        p_categoria,
        p_linea,
        p_temporada,
        p_descripcion,
        p_precio_venta,
        p_id_disenador
    );
END$$

DROP PROCEDURE IF EXISTS sp_UpdatePrenda$$
CREATE PROCEDURE sp_UpdatePrenda(
    IN p_id_prenda INT,
    IN p_codigo VARCHAR(50),
    IN p_nombre VARCHAR(120),
    IN p_categoria VARCHAR(80),
    IN p_linea VARCHAR(80),
    IN p_temporada VARCHAR(80),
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

DROP PROCEDURE IF EXISTS sp_InsertPrendaImagen$$
CREATE PROCEDURE sp_InsertPrendaImagen(
    IN p_codigo VARCHAR(50),
    IN p_nombre VARCHAR(120),
    IN p_categoria VARCHAR(80),
    IN p_linea VARCHAR(80),
    IN p_temporada VARCHAR(80),
    IN p_descripcion TEXT,
    IN p_precio_venta DECIMAL(12,2),
    IN p_id_disenador INT,
    IN p_imagen_ruta VARCHAR(255)
)
BEGIN
    INSERT INTO prendas (
        codigo,
        nombre,
        categoria,
        linea,
        temporada,
        descripcion,
        precio_venta,
        id_disenador,
        imagen_ruta
    )
    VALUES (
        p_codigo,
        p_nombre,
        p_categoria,
        p_linea,
        p_temporada,
        p_descripcion,
        p_precio_venta,
        p_id_disenador,
        NULLIF(TRIM(p_imagen_ruta), '')
    );
END$$

DROP PROCEDURE IF EXISTS sp_UpdatePrendaImagen$$
CREATE PROCEDURE sp_UpdatePrendaImagen(
    IN p_id_prenda INT,
    IN p_codigo VARCHAR(50),
    IN p_nombre VARCHAR(120),
    IN p_categoria VARCHAR(80),
    IN p_linea VARCHAR(80),
    IN p_temporada VARCHAR(80),
    IN p_descripcion TEXT,
    IN p_precio_venta DECIMAL(12,2),
    IN p_id_disenador INT,
    IN p_imagen_ruta VARCHAR(255)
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
        id_disenador = p_id_disenador,
        imagen_ruta = NULLIF(TRIM(p_imagen_ruta), '')
    WHERE id_prenda = p_id_prenda;
END$$

DELIMITER ;
