from config.settings import settings
from config.db_service import DBService
from core.controller import AppController

if __name__ == "__main__":
    # Inicializa la conexión a la DB
    db_service = DBService(
        host=settings.DB_HOST,
        port=settings.DB_PORT,
        user=settings.DB_USER,
        password=settings.DB_PASS,
        database=settings.DB_NAME
    )

    # Inicializa el controlador principal
    app = AppController(db_service, settings)
    app.run()
