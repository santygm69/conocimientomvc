from models.database import Database


class PatronModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllPatron", fetch=True)

    def get_by_id(self, id_patron: int):
        rows = self.db.call_procedure("sp_GetPatronById", (id_patron,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertPatron", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdatePatron", data, fetch=False)

    def delete(self, id_patron: int):
        return self.db.call_procedure("sp_DeletePatron", (id_patron,), fetch=False)
