from models.database import Database


class TallaModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllTalla", fetch=True)

    def get_by_id(self, id_talla: int):
        rows = self.db.call_procedure("sp_GetTallaById", (id_talla,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertTalla", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateTalla", data, fetch=False)

    def delete(self, id_talla: int):
        return self.db.call_procedure("sp_DeleteTalla", (id_talla,), fetch=False)
