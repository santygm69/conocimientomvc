from models.database import Database


class AssetModel:
    def __init__(self):
        self.db = Database()

    def get_all(self):
        return self.db.call_procedure("sp_GetAllAsset", fetch=True)

    def get_by_id(self, AssetID: int):
        rows = self.db.call_procedure("sp_GetAssetById", (AssetID,), fetch=True)
        return rows[0] if rows else None

    def insert(self, data: tuple):
        return self.db.call_procedure("sp_InsertAsset", data, fetch=False)

    def update(self, data: tuple):
        return self.db.call_procedure("sp_UpdateAsset", data, fetch=False)

    def delete(self, AssetID: int):
        return self.db.call_procedure("sp_DeleteAsset", (AssetID,), fetch=False)
