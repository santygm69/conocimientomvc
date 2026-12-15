from models.database import Database


class InventarioTiendaModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllInventarioTienda", fetch=True)

    def get_by_id(self, id_inventario: int):
        rows = self.db.call_procedure("sp_GetInventarioTiendaById", (id_inventario,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertInventarioTienda", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateInventarioTienda", data, fetch=False)

    def delete(self, id_inventario: int):
        return self.db.call_procedure("sp_DeleteInventarioTienda", (id_inventario,), fetch=False)
