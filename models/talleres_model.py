from models.database import Database


class TallerModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllTaller", fetch=True)

    def get_by_id(self, id_taller: int):
        rows = self.db.call_procedure("sp_GetTallerById", (id_taller,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertTaller", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateTaller", data, fetch=False)

    def delete(self, id_taller: int):
        return self.db.call_procedure("sp_DeleteTaller", (id_taller,), fetch=False)
