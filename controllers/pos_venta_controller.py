from datetime import datetime, timedelta
from tkinter import messagebox
from models.database import Database
from utils.print_invoice import generate_invoice_pdf, open_or_print_file


class PosVentaController:
    def __init__(self, view):
        self.view = view
        self.db = Database()

    def load_pos_catalogs(self):
        prod_rows = self.db.execute_query(
            """
            SELECT
                inv.id_inventario,
                p.id_prenda,
                p.codigo,
                p.nombre AS prenda,
                t.id_talla,
                t.nombre_talla AS talla,
                c.id_color,
                c.nombre_color AS color,
                ti.id_tienda,
                ti.nombre AS tienda,
                inv.cantidad AS stock,
                COALESCE(inv.precio_actual, p.precio_venta, 0) AS precio
            FROM inventario_tienda inv
            INNER JOIN prendas p ON inv.id_prenda = p.id_prenda
            LEFT JOIN tallas t ON inv.id_talla = t.id_talla
            LEFT JOIN colores c ON inv.id_color = c.id_color
            LEFT JOIN tiendas ti ON inv.id_tienda = ti.id_tienda
            WHERE inv.cantidad > 0
            ORDER BY p.nombre ASC
            """,
            fetch=True,
        )
        if not prod_rows:
            prod_rows = self.db.execute_query(
                """
                SELECT
                    NULL AS id_inventario,
                    p.id_prenda,
                    p.codigo,
                    p.nombre AS prenda,
                    NULL AS id_talla,
                    'M' AS talla,
                    NULL AS id_color,
                    'Negro' AS color,
                    NULL AS id_tienda,
                    'General' AS tienda,
                    100 AS stock,
                    COALESCE(p.precio_venta, 0) AS precio
                FROM prendas p
                ORDER BY p.nombre ASC
                """,
                fetch=True,
            )

        tiendas = self.db.execute_query("SELECT id_tienda, codigo, nombre, ubicacion FROM tiendas ORDER BY id_tienda ASC", fetch=True)
        clientes = self.db.execute_query("SELECT id_cliente, documento, nombre, telefono, correo FROM clientes ORDER BY id_cliente ASC", fetch=True)
        talleres = self.db.execute_query("SELECT id_taller, codigo, nombre FROM talleres ORDER BY id_taller ASC", fetch=True)
        colecciones = self.db.execute_query("SELECT id_coleccion, nombre FROM colecciones ORDER BY id_coleccion ASC", fetch=True)
        tallas = self.db.execute_query("SELECT id_talla, nombre_talla FROM tallas ORDER BY id_talla ASC", fetch=True)
        colores = self.db.execute_query("SELECT id_color, nombre_color FROM colores ORDER BY id_color ASC", fetch=True)

        self.view.set_catalogs(prod_rows, tiendas, clientes, talleres, colecciones, tallas=tallas, colores=colores)

    def process_sale(
        self,
        cart_items: list,
        id_tienda: int,
        id_cliente,
        vendedor: str,
        forma_pago: str,
        id_taller,
        id_coleccion,
        generar_factura: bool = True,
        es_despacho: bool = False,
        despacho_data: dict = None,
    ):
        if not cart_items:
            raise ValueError("El carrito está vacío. Agregue al menos un producto.")
        if not id_cliente:
            raise ValueError("Seleccione un cliente válido.")
        if not id_tienda:
            raise ValueError("Seleccione una tienda válida.")
        if not vendedor:
            raise ValueError("Ingrese el nombre del vendedor.")

        if es_despacho:
            despacho_data = despacho_data or {}
            if not despacho_data.get("direccion") or not despacho_data.get("departamento") or not despacho_data.get("ciudad") or not despacho_data.get("telefono"):
                raise ValueError("Para modalidad 'Despacho' complete Dirección, Departamento, Ciudad y Teléfono.")

        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            now = datetime.now()
            now_str = now.strftime("%Y-%m-%d %H:%M:%S")
            today_str = now.strftime("%Y-%m-%d")
            req_date_str = (now + timedelta(days=7)).strftime("%Y-%m-%d")
            tag = now.strftime("%Y%m%d%H%M%S%f")[-10:]

            subtotal_total = sum(float(it["subtotal"]) for it in cart_items)
            iva_total = round(subtotal_total * 0.19, 2)
            gran_total = round(subtotal_total + iva_total, 2)

            num_orden = f"OP-{tag}"
            cursor.execute(
                """
                INSERT INTO ordenes_produccion
                    (numero_orden, fecha, id_coleccion, id_taller, fecha_requerida, prioridad, estado)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                """,
                (num_orden, today_str, id_coleccion, id_taller, req_date_str, "Media", "Pendiente"),
            )
            id_orden = cursor.lastrowid

            num_transaccion = f"VTA-{tag}"
            cursor.execute(
                """
                INSERT INTO ventas
                    (numero_transaccion, fecha_hora, id_tienda, id_cliente, vendedor, forma_pago, total, comprobante)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (num_transaccion, now_str, id_tienda, id_cliente, vendedor, forma_pago, gran_total, "Factura"),
            )
            id_venta = cursor.lastrowid

            detalles_orden_para_pdf = []
            for it in cart_items:
                cursor.execute(
                    """
                    INSERT INTO detalle_orden (id_orden, id_prenda, talla, color, cantidad)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (id_orden, it["id_prenda"], it["talla"], it["color"], it["cantidad"]),
                )

                detalles_orden_para_pdf.append({
                    "codigo": it.get("codigo") or it["id_prenda"],
                    "prenda": it["prenda"],
                    "talla": it["talla"],
                    "color": it["color"],
                    "cantidad": it["cantidad"],
                    "precio_unitario": it["precio_unitario"],
                    "subtotal": it["subtotal"],
                })

                estado_item = it.get("estado") or "pendiente de pago"
                cursor.execute(
                    """
                    INSERT INTO detalle_venta
                        (id_venta, id_prenda, id_talla, id_color, cantidad, precio_unitario, descuento, estado)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        id_venta,
                        it["id_prenda"],
                        it["id_talla"],
                        it["id_color"],
                        it["cantidad"],
                        it["precio_unitario"],
                        it["descuento"],
                        estado_item,
                    ),
                )

                if it.get("id_inventario"):
                    cursor.execute(
                        """
                        UPDATE inventario_tienda
                        SET cantidad = GREATEST(cantidad - %s, 0)
                        WHERE id_inventario = %s
                        """,
                        (it["cantidad"], it["id_inventario"]),
                    )

            despacho_dict = {}
            if es_despacho and despacho_data:
                cursor.execute(
                    """
                    INSERT INTO despachos
                        (id_cliente, id_orden, id_venta, direccion, pais, departamento, ciudad, observacion, telefono, estado_despacho, fecha_despacho)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        id_cliente,
                        id_orden,
                        id_venta,
                        despacho_data["direccion"],
                        despacho_data.get("pais") or "Colombia",
                        despacho_data["departamento"],
                        despacho_data["ciudad"],
                        despacho_data.get("observacion") or "",
                        despacho_data["telefono"],
                        "Pendiente",
                        now_str,
                    ),
                )
                despacho_dict = {
                    "id_despacho": cursor.lastrowid,
                    "direccion": despacho_data["direccion"],
                    "pais": despacho_data.get("pais") or "Colombia",
                    "departamento": despacho_data["departamento"],
                    "ciudad": despacho_data["ciudad"],
                    "observacion": despacho_data.get("observacion") or "",
                    "telefono": despacho_data["telefono"],
                    "estado_despacho": "Pendiente",
                }

            cursor.execute("SELECT * FROM clientes WHERE id_cliente = %s", (id_cliente,))
            cliente_dict = cursor.fetchone() or {}

            cursor.execute("SELECT * FROM tiendas WHERE id_tienda = %s", (id_tienda,))
            tienda_dict = cursor.fetchone() or {}

            orden_dict = {"id_orden": id_orden, "numero_orden": num_orden}
            venta_dict = {
                "id_venta": id_venta,
                "numero_transaccion": num_transaccion,
                "vendedor": vendedor,
                "forma_pago": forma_pago,
                "comprobante": "Factura",
            }

            factura_dict = None
            num_factura = None
            if generar_factura:
                num_factura = f"FAC-{tag}"
                modalidad_txt = "Despacho" if es_despacho else "Entrega física"
                obs_txt = f"Venta {num_transaccion} | Orden {num_orden} | Modalidad: {modalidad_txt} | Vendedor: {vendedor}"
                cursor.execute(
                    """
                    INSERT INTO Factura
                        (NumeroFactura, FechaFactura, ClienteID, OrdenID, Subtotal, IVA, Total, MetodoPago, EstadoFactura, Observaciones)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (num_factura, now_str, id_cliente, id_orden, round(subtotal_total, 2), iva_total, gran_total, forma_pago, "Pendiente", obs_txt),
                )
                factura_dict = {
                    "NumeroFactura": num_factura,
                    "FechaFactura": now_str,
                    "ClienteID": id_cliente,
                    "OrdenID": id_orden,
                    "Subtotal": round(subtotal_total, 2),
                    "IVA": iva_total,
                    "Total": gran_total,
                    "MetodoPago": forma_pago,
                    "EstadoFactura": "Pendiente",
                    "Observaciones": obs_txt,
                }

            conn.commit()

            pdf_path = None
            if factura_dict:
                pdf_path = generate_invoice_pdf(
                    factura_dict,
                    cliente=cliente_dict,
                    tienda=tienda_dict,
                    venta=venta_dict,
                    orden=orden_dict,
                    despacho=despacho_dict,
                    detalles_orden=detalles_orden_para_pdf,
                )
                open_or_print_file(pdf_path, send_to_printer=False)

            self.view._clear_cart()
            self.load_pos_catalogs()

            msg = (
                f"Pedido registrado con éxito:\n"
                f"• Orden: {num_orden} (ID {id_orden})\n"
                f"• Venta: {num_transaccion} (ID {id_venta})\n"
                f"• Modalidad: {'Despacho a domicilio' if es_despacho else 'Entrega física'}\n"
                f"• Estado detalle venta: pendiente de pago\n"
                f"• Total: $ {gran_total:,.2f}"
            )
            if num_factura:
                msg += f"\n• Factura: {num_factura}"
            if pdf_path:
                msg += f"\n• PDF generado: {pdf_path}"
            messagebox.showinfo("Pedido Registrado", msg, parent=self.view)

        except Exception as e:
            conn.rollback()
            raise RuntimeError(f"No se pudo completar el registro: {e}") from e
        finally:
            cursor.close()
            if conn.is_connected():
                conn.close()
