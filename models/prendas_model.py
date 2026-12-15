from models.database import Database


class PrendaModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllPrenda", fetch=True)

    def get_by_id(self, id_prenda: int):
        rows = self.db.call_procedure("sp_GetPrendaById", (id_prenda,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertPrenda", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdatePrenda", data, fetch=False)

    def delete(self, id_prenda: int):
        return self.db.call_procedure("sp_DeletePrenda", (id_prenda,), fetch=False)
