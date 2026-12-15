from models.database import Database


class ClienteModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllCliente", fetch=True)

    def get_by_id(self, id_cliente: int):
        rows = self.db.call_procedure("sp_GetClienteById", (id_cliente,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertCliente", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateCliente", data, fetch=False)

    def delete(self, id_cliente: int):
        return self.db.call_procedure("sp_DeleteCliente", (id_cliente,), fetch=False)
