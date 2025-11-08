import tempfile
import shutil
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import logging

log = logging.getLogger(__name__)

class BrowserService:
    def __init__(self, download_path: str, use_temp_profile: bool = True):
        self.download_path = str(Path(download_path).resolve())
        self.use_temp_profile = use_temp_profile
        self.profile_dir = None
        self.driver = None

    def start(self):
        opts = Options()
        opts.add_argument("--start-maximized")
        opts.add_argument("--no-sandbox")
        opts.add_argument("--disable-dev-shm-usage")

        prefs = {
            "download.default_directory": self.download_path,
            "download.prompt_for_download": False,
            "download.directory_upgrade": True,
            "safebrowsing.enabled": True,
        }
        opts.add_experimental_option("prefs", prefs)

        if self.use_temp_profile:
            tmpdir = tempfile.mkdtemp(prefix="sige_profile_")
            self.profile_dir = tmpdir
            opts.add_argument(f"--user-data-dir={tmpdir}")
            log.info(f"Usando perfil temporal: {tmpdir}")

        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opts)
        return self.driver

    def stop(self):
        try:
            if self.driver:
                self.driver.quit()
        finally:
            if self.profile_dir:
                shutil.rmtree(self.profile_dir, ignore_errors=True)
