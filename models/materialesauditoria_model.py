from models.database import Database


class MaterialesAuditoriaModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllMaterialesAuditoria", fetch=True)

    def get_by_id(self, AuditoriaID: int):
        rows = self.db.call_procedure("sp_GetMaterialesAuditoriaById", (AuditoriaID,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertMaterialesAuditoria", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateMaterialesAuditoria", data, fetch=False)

    def delete(self, AuditoriaID: int):
        return self.db.call_procedure("sp_DeleteMaterialesAuditoria", (AuditoriaID,), fetch=False)
