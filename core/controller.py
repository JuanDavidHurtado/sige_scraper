from core.scraper_controller import ScraperController
import logging

log = logging.getLogger(__name__)

class AppController:
    def __init__(self, db_service, params):
        self.db_service = db_service
        self.params = params

    def run(self):
        log.info("Iniciando controlador principal...")
        scraper_controller = ScraperController(self.db_service, self.params)
        scraper_controller.run_scraper()
