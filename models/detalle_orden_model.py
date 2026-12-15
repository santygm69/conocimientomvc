from models.database import Database


class DetalleOrdenModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllDetalleOrden", fetch=True)

    def get_by_id(self, id_detalle: int):
        rows = self.db.call_procedure("sp_GetDetalleOrdenById", (id_detalle,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertDetalleOrden", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateDetalleOrden", data, fetch=False)

    def delete(self, id_detalle: int):
        return self.db.call_procedure("sp_DeleteDetalleOrden", (id_detalle,), fetch=False)
