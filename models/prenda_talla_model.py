from models.database import Database


class PrendaTallaModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllPrendaTalla", fetch=True)

    def get_by_id(self, id_prenda: int, id_talla: int):
        rows = self.db.call_procedure("sp_GetPrendaTallaById", (id_prenda, id_talla,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertPrendaTalla", data, fetch=False)

    def update(self, _data: tuple):
        raise ValueError("Esta tabla de relación solo contiene llaves primarias.")

    def delete(self, id_prenda: int, id_talla: int):
        return self.db.call_procedure("sp_DeletePrendaTalla", (id_prenda, id_talla,), fetch=False)
