from models.database import Database


class DisenadorModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllDisenador", fetch=True)

    def get_by_id(self, id_disenador: int):
        rows = self.db.call_procedure("sp_GetDisenadorById", (id_disenador,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertDisenador", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateDisenador", data, fetch=False)

    def delete(self, id_disenador: int):
        return self.db.call_procedure("sp_DeleteDisenador", (id_disenador,), fetch=False)
