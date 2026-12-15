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
