from models.database import Database


class MaterialModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllMaterial", fetch=True)

    def get_by_id(self, id_material: int):
        rows = self.db.call_procedure("sp_GetMaterialById", (id_material,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertMaterial", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateMaterial", data, fetch=False)

    def delete(self, id_material: int):
        return self.db.call_procedure("sp_DeleteMaterial", (id_material,), fetch=False)
