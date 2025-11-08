import os
from dotenv import load_dotenv
from config.db_service import DBService
from models.parametros_model import ParametrosModel

load_dotenv()

class Settings:
    DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
    DB_PORT = int(os.getenv("DB_PORT", 3306))
    DB_USER = os.getenv("DB_USER", "root")
    DB_PASS = os.getenv("DB_PASS", "")
    DB_NAME = os.getenv("DB_NAME", "sige_satelite")

    DOWNLOAD_PATH = os.getenv("DOWNLOAD_PATH", "./data/downloads")

    def __init__(self):
        db = DBService(
            host=self.DB_HOST,
            port=self.DB_PORT,
            user=self.DB_USER,
            password=self.DB_PASS,
            database=self.DB_NAME
        )

        parametros_model = ParametrosModel(db)
        parametros = parametros_model.obtener_parametros()
        if parametros:
            self.SIGE_URL = parametros.get("sige_url")
            self.SIGE_USER = parametros.get("sige_user")
            self.SIGE_PASS = parametros.get("sige_pass")
        else:
            raise ValueError("No se encontraron credenciales SIGE en la base de datos.")

        db.close()

settings = Settings()
