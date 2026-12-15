import mysql.connector
from mysql.connector import Error


class Database:
    def __init__(self):
        self.config = {
            "host": "localhost",
            "port": 3306,
            "user": "root",
            "password": "",
            "database": "DBventasRopaNathala",
            "charset": "utf8mb4",
        }

    def get_connection(self):
        return mysql.connector.connect(**self.config)

    def call_procedure(self, proc_name: str, args: tuple = (), fetch: bool = False):
        conn = None
        cursor = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.callproc(proc_name, args)
            if fetch:
                rows = []
                for result in cursor.stored_results():
                    rows.extend(result.fetchall())
                return rows
            conn.commit()
            return True
        except Error as e:
            if conn:
                conn.rollback()
            raise RuntimeError(self._translate_mysql_error(e)) from e
        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()

    def execute_query(self, query: str, params: tuple = (), fetch: bool = False):
        conn = None
        cursor = None
        try:
            conn = self.get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute(query, params)
            if fetch:
                return cursor.fetchall()
            conn.commit()
            return cursor.rowcount
        except Error as e:
            if conn:
                conn.rollback()
            raise RuntimeError(self._translate_mysql_error(e)) from e
        finally:
            if cursor:
                cursor.close()
            if conn and conn.is_connected():
                conn.close()

    @staticmethod
    def _translate_mysql_error(err: Error) -> str:
        errno = getattr(err, "errno", None)
        msg = str(err)
        if errno == 1451:
            return "No se puede eliminar este registro porque tiene registros asociados en otra tabla."
        if errno == 1452:
            return "Error de llave foránea: Verifique que los IDs seleccionados existan."
        if errno == 1062:
            return "Registro duplicado: Ya existe un registro con ese código o valor único."
        if errno == 1644:
            return err.msg or msg
        if errno in (2003, 1045, 1049):
            return f"Error de conexión con MySQL ({errno}): Revise models/database.py.\nDetalle: {msg}"
        return f"Error de base de datos MySQL: {msg}"
