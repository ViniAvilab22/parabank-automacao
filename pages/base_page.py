
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def acessar(self, url):
        self.driver.get(url)

    def clicar(self, locator):
        elemento = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        elemento.click()

    def preencher(self, locator, valor):
        elemento = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        elemento.clear()
        elemento.send_keys(valor)

    def obter_texto(self, locator):
        elemento = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        return elemento.text

    def elemento_visivel(self, locator):
        try:
            self.wait.until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except Exception:
            return False
