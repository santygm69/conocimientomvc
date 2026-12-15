from models.database import Database


class DespachoModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllDespacho", fetch=True)

    def get_by_id(self, id_despacho: int):
        rows = self.db.call_procedure("sp_GetDespachoById", (id_despacho,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertDespacho", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateDespacho", data, fetch=False)

    def delete(self, id_despacho: int):
        return self.db.call_procedure("sp_DeleteDespacho", (id_despacho,), fetch=False)

    def get_order_details(self, id_orden: int):
        if not id_orden:
            return []
        return self.db.execute_query(
            """
            SELECT d.id_detalle, d.id_orden, d.id_prenda, p.codigo, p.nombre AS prenda,
                   d.talla, d.color, d.cantidad
            FROM detalle_orden d
            LEFT JOIN prendas p ON d.id_prenda = p.id_prenda
            WHERE d.id_orden = %s
            ORDER BY d.id_detalle ASC
            """,
            (id_orden,),
            fetch=True,
        )
