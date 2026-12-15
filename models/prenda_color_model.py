from models.database import Database


class PrendaColorModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllPrendaColor", fetch=True)

    def get_by_id(self, id_prenda: int, id_color: int):
        rows = self.db.call_procedure("sp_GetPrendaColorById", (id_prenda, id_color,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertPrendaColor", data, fetch=False)

    def update(self, _data: tuple):
        raise ValueError("Esta tabla de relación solo contiene llaves primarias.")

    def delete(self, id_prenda: int, id_color: int):
        return self.db.call_procedure("sp_DeletePrendaColor", (id_prenda, id_color,), fetch=False)
