from loguru import logger
import os

def get_logger():
    """
    Configuración estándar del logger para toda la app.
    """
    log_path = "./data/logs"
    os.makedirs(log_path, exist_ok=True)
    logger.add(f"{log_path}/app.log", rotation="1 week", retention="4 weeks", level="INFO")
    return logger
