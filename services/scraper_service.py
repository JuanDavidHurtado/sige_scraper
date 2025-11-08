import os
import time
import random
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.alert import Alert
from selenium.common.exceptions import TimeoutException
from utils.logger import get_logger

logger = get_logger()

def human_typing(element, text):
    for ch in text:
        element.send_keys(ch)
        time.sleep(random.uniform(0.03, 0.1))

class ScraperService:
    def __init__(self, driver, url, user, password, download_path):
        self.driver = driver
        self.url = url
        self.user = user
        self.password = password
        self.download_path = download_path
        self.wait = WebDriverWait(driver, 15)

    def login(self):
        logger.info("Abriendo página de login...")
        self.driver.get(self.url)
        try:
            user_el = self.wait.until(EC.presence_of_element_located((By.ID, "usuario")))
            pass_el = self.wait.until(EC.presence_of_element_located((By.ID, "clave")))
        except TimeoutException:
            logger.error("Campos de login no encontrados.")
            return False

        human_typing(user_el, self.user)
        human_typing(pass_el, self.password)

        try:
            btn = self.driver.find_element(By.ID, "ingresar-res")
            btn.click()
        except Exception:
            self.driver.execute_script("document.getElementById('ingresar-res').click();")

        # Capturar alert de login fallido
        try:
            WebDriverWait(self.driver, 3).until(EC.alert_is_present())
            alert = Alert(self.driver)
            logger.error(f"Alerta detectada: {alert.text}")
            alert.accept()
            return False
        except Exception:
            pass

        try:
            WebDriverWait(self.driver, 15).until(lambda d: "Login" not in d.current_url)
            logger.info(f"Login exitoso. URL actual: {self.driver.current_url}")
            return True
        except TimeoutException:
            logger.error("Login no completado.")
            return False

    def close_news_popup(self):
        try:
            modal = WebDriverWait(self.driver, 8).until(
                EC.visibility_of_element_located(
                    (By.XPATH, "//div[contains(@class,'ui-dialog') and .//span[text()='Noticias Importantes']]")
                )
            )
            close_button = modal.find_element(
                By.XPATH,
                ".//div[contains(@class,'ui-dialog-buttonpane')]//button[span[text()='Cerrar']]"
            )
            try:
                close_button.click()
            except Exception:
                self.driver.execute_script("arguments[0].click();", close_button)
            logger.info("Modal cerrado.")
            return True
        except TimeoutException:
            logger.info("No apareció modal.")
            return False
        except Exception as e:
            logger.warning(f"No se pudo cerrar modal: {e}")
            return False

    def navigate_to_datos_generales(self):
        try:
            datos_generales = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//a[normalize-space(text())='Datos Generales']"))
            )
            datos_generales.click()
            time.sleep(1)
            idoneidad = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//a[contains(@href, 'MantDocente') or contains(text(), 'Idoneidad Docente')]"))
            )
            idoneidad.click()

            # Capturar alert de confirmación
            while True:
                try:
                    alert = self.driver.switch_to.alert
                    logger.info(f"Alert detectado: {alert.text}")
                    alert.accept()
                    time.sleep(1)
                except Exception:
                    break

            return True
        except Exception as e:
            logger.error(f"Error navegando a 'Idoneidad Docente': {e}")
            return False

    def download_docentes_list(self):
        try:
            # Captura alert previo si existe
            while True:
                try:
                    alert = self.driver.switch_to.alert
                    logger.info(f"Alert detectado antes de descarga: {alert.text}")
                    alert.accept()
                    time.sleep(1)
                except Exception:
                    break

            boton_descarga = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//p[contains(text(), 'Listado de docentes')]"))
            )
            try:
                boton_descarga.click()
            except Exception:
                self.driver.execute_script("arguments[0].click();", boton_descarga)

            before = set(os.listdir(self.download_path))
            timeout = time.time() + 60  # Timeout de 60 segundos por si tarda la descarga
            while time.time() < timeout:
                after = set(os.listdir(self.download_path))
                new_files = after - before
                if new_files:
                    filename = new_files.pop()
                    logger.info(f"Archivo descargado: {filename}")
                    return os.path.join(self.download_path, filename)
                time.sleep(1)
            logger.warning("No se detectó archivo descargado.")
            return None
        except Exception as e:
            logger.error(f"Error descargando listado: {e}")
            return None
