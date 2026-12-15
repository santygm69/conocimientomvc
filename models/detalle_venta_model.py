from models.database import Database


class DetalleVentaModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllDetalleVenta", fetch=True)

    def get_by_id(self, id_detalle_venta: int):
        rows = self.db.call_procedure("sp_GetDetalleVentaById", (id_detalle_venta,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertDetalleVenta", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateDetalleVenta", data, fetch=False)

    def delete(self, id_detalle_venta: int):
        return self.db.call_procedure("sp_DeleteDetalleVenta", (id_detalle_venta,), fetch=False)
