from models.database import Database


class FacturaModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllFactura", fetch=True)

    def get_by_id(self, FacturaID: int):
        rows = self.db.call_procedure("sp_GetFacturaById", (FacturaID,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertFactura", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateFactura", data, fetch=False)

    def delete(self, FacturaID: int):
        return self.db.call_procedure("sp_DeleteFactura", (FacturaID,), fetch=False)
