from models.database import Database


class ColeccionModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllColeccion", fetch=True)

    def get_by_id(self, id_coleccion: int):
        rows = self.db.call_procedure("sp_GetColeccionById", (id_coleccion,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertColeccion", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateColeccion", data, fetch=False)

    def delete(self, id_coleccion: int):
        return self.db.call_procedure("sp_DeleteColeccion", (id_coleccion,), fetch=False)
