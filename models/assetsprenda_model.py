from models.database import Database


class AssetsPrendaModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllAssetsPrenda", fetch=True)

    def get_by_id(self, AssetPrendaID: int):
        rows = self.db.call_procedure("sp_GetAssetsPrendaById", (AssetPrendaID,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertAssetsPrenda", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateAssetsPrenda", data, fetch=False)

    def delete(self, AssetPrendaID: int):
        return self.db.call_procedure("sp_DeleteAssetsPrenda", (AssetPrendaID,), fetch=False)
