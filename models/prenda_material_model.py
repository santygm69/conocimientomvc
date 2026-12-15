from models.database import Database


class PrendaMaterialModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllPrendaMaterial", fetch=True)

    def get_by_id(self, id_prenda_material: int):
        rows = self.db.call_procedure("sp_GetPrendaMaterialById", (id_prenda_material,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertPrendaMaterial", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdatePrendaMaterial", data, fetch=False)

    def delete(self, id_prenda_material: int):
        return self.db.call_procedure("sp_DeletePrendaMaterial", (id_prenda_material,), fetch=False)
