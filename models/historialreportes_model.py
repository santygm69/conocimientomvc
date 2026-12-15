from models.database import Database


class HistorialReporteModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllHistorialReporte", fetch=True)

    def get_by_id(self, HistorialID: int):
        rows = self.db.call_procedure("sp_GetHistorialReporteById", (HistorialID,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertHistorialReporte", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateHistorialReporte", data, fetch=False)

    def delete(self, HistorialID: int):
        return self.db.call_procedure("sp_DeleteHistorialReporte", (HistorialID,), fetch=False)
