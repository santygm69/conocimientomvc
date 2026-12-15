from models.database import Database


class ControlCalidadModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllControlCalidad", fetch=True)

    def get_by_id(self, id_control: int):
        rows = self.db.call_procedure("sp_GetControlCalidadById", (id_control,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertControlCalidad", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateControlCalidad", data, fetch=False)

    def delete(self, id_control: int):
        return self.db.call_procedure("sp_DeleteControlCalidad", (id_control,), fetch=False)
