from models.database import Database


class ColorModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllColor", fetch=True)

    def get_by_id(self, id_color: int):
        rows = self.db.call_procedure("sp_GetColorById", (id_color,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertColor", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateColor", data, fetch=False)

    def delete(self, id_color: int):
        return self.db.call_procedure("sp_DeleteColor", (id_color,), fetch=False)
