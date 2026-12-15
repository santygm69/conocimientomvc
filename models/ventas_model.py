from models.database import Database


class VentaModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllVenta", fetch=True)

    def get_by_id(self, id_venta: int):
        rows = self.db.call_procedure("sp_GetVentaById", (id_venta,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertVenta", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateVenta", data, fetch=False)

    def delete(self, id_venta: int):
        return self.db.call_procedure("sp_DeleteVenta", (id_venta,), fetch=False)
