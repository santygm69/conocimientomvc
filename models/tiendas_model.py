from models.database import Database


class TiendaModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllTienda", fetch=True)

    def get_by_id(self, id_tienda: int):
        rows = self.db.call_procedure("sp_GetTiendaById", (id_tienda,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertTienda", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateTienda", data, fetch=False)

    def delete(self, id_tienda: int):
        return self.db.call_procedure("sp_DeleteTienda", (id_tienda,), fetch=False)
