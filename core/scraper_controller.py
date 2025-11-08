import os
import pandas as pd
import logging
from services.browser_service import BrowserService
from services.scraper_service import ScraperService
from models.docentes_model import DocentesModel

log = logging.getLogger(__name__)

class ScraperController:
    def __init__(self, db_service, params):
        self.db_service = db_service
        self.params = params

    def run_scraper(self):
        # Inicializa navegador
        browser = BrowserService(download_path=self.params.DOWNLOAD_PATH)
        driver = browser.start()

        # Inicializa scraper
        scraper = ScraperService(
            driver=driver,
            url=self.params.SIGE_URL,
            user=self.params.SIGE_USER,
            password=self.params.SIGE_PASS,
            download_path=self.params.DOWNLOAD_PATH
        )

        docentes_model = DocentesModel(self.db_service)

        try:
            # LOGIN
            if not scraper.login():
                log.error("Login fallido. Revisa credenciales SIGE.")
                return

            # Cierra modal y navega
            scraper.close_news_popup()
            scraper.navigate_to_datos_generales()

            # DESCARGA ARCHIVO
            archivo = scraper.download_docentes_list()
            if not archivo:
                log.warning("No se descargó ningún archivo.")
                return

            log.info(f"Archivo descargado: {archivo}")

            # Detecta separador (CSV) y lee con encoding correcto
            sep = ';' if archivo.endswith('.csv') else ','
            df = pd.read_csv(archivo, sep=sep, encoding='latin1')

            # INSERTAR EN LA TABLA
            for _, row in df.iterrows():
                docente_data = {
                    "DOC_RUN": row.get("DOC_RUN"),
                    "DOC_DV": row.get("DOC_DV"),
                    "DOC_NOMBRE": row.get("DOC_NOMBRE"),
                    "DOC_PATERNO": row.get("DOC_PATERNO"),
                    "DOC_MATERNO": row.get("DOC_MATERNO"),
                    "DOC_GENERO": row.get("DOC_GENERO"),
                    "DOC_FEC_NAC": row.get("DOC_FEC_NAC"),
                    "RBD": row.get("RBD"),
                    "NOMBRE_ESTA": row.get("NOMBRE_ESTA"),
                    "FUNCION_PRINCIPAL": row.get("FUNCION_PRINCIPAL"),
                    "FUNCION_SECUNDARIA": row.get("FUNCION_SECUNDARIA"),
                    "HORAS_CONTRATO": int(row.get("HORAS_CONTRATO") or 0),
                    "HORAS_INGLES": int(row.get("HORAS_INGLES") or 0),
                    "HORAS_DIRECTIVAS": int(row.get("HORAS_DIRECTIVAS") or 0),
                    "HORAS_TECNICO_PEDAGOGICA": int(row.get("HORAS_TECNICO_PEDAGOGICA") or 0),
                    "HORAS_AULA": int(row.get("HORAS_AULA") or 0),
                    "HORAS_PEDAGOGICAS_FUNCION_1": int(row.get("HORAS_PEDAGOGICAS_FUNCION_1") or 0),
                    "HORAS_PEDAGOGICAS_FUNCION_2": int(row.get("HORAS_PEDAGOGICAS_FUNCION_2") or 0),
                    "SECTOR_FUNCION_1": row.get("SECTOR_FUNCION_1"),
                    "SUB_SECTOR_FUNCION_1": row.get("SUB_SECTOR_FUNCION_1"),
                    "SECTOR_FUNCION_2": row.get("SECTOR_FUNCION_2"),
                    "SUB_SECTOR_FUNCION_2": row.get("SUB_SECTOR_FUNCION_2"),
                    "ESTADO_IDONEIDAD": row.get("ESTADO_IDONEIDAD"),
                }
                docentes_model.guardar_docente(docente_data)

            log.info(f"Se insertaron {len(df)} registros en la tabla 'idoneidad_docente'.")

        except Exception as e:
            log.error(f"Error procesando archivo o insertando datos: {e}")

        finally:
            browser.stop()
            self.db_service.close()
