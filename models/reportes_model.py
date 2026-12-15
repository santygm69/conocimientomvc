from models.database import Database


class ReporteModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllReporte", fetch=True)

    def get_by_id(self, ReporteID: int):
        rows = self.db.call_procedure("sp_GetReporteById", (ReporteID,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertReporte", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateReporte", data, fetch=False)

    def delete(self, ReporteID: int):
        return self.db.call_procedure("sp_DeleteReporte", (ReporteID,), fetch=False)
