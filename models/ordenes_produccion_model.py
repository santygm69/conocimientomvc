from models.database import Database


class OrdenProduccionModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllOrdenProduccion", fetch=True)

    def get_by_id(self, id_orden: int):
        rows = self.db.call_procedure("sp_GetOrdenProduccionById", (id_orden,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertOrdenProduccion", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateOrdenProduccion", data, fetch=False)

    def delete(self, id_orden: int):
        return self.db.call_procedure("sp_DeleteOrdenProduccion", (id_orden,), fetch=False)
