
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class RegisterPage(BasePage):

    URL = "https://parabank.parasoft.com/parabank/register.htm"

    # Locators
    FIRST_NAME = (By.ID, "customer.firstName")
    LAST_NAME = (By.ID, "customer.lastName")
    ADDRESS = (By.ID, "customer.address.street")
    CITY = (By.ID, "customer.address.city")
    STATE = (By.ID, "customer.address.state")
    ZIP_CODE = (By.ID, "customer.address.zipCode")
    PHONE = (By.ID, "customer.phoneNumber")
    SSN = (By.ID, "customer.ssn")
    USERNAME = (By.ID, "customer.username")
    PASSWORD = (By.ID, "customer.password")
    CONFIRM_PASSWORD = (By.ID, "repeatedPassword")

    REGISTER_BUTTON = (
        By.CSS_SELECTOR,
        "#customerForm input[type='submit']"
    )
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".error")

    def acessar_pagina(self):
        self.acessar(self.URL)

    def preencher_cadastro(self, dados):
        campos = {
            self.FIRST_NAME: dados["first_name"],
            self.LAST_NAME: dados["last_name"],
            self.ADDRESS: dados["address"],
            self.CITY: dados["city"],
            self.STATE: dados["state"],
            self.ZIP_CODE: dados["zip_code"],
            self.PHONE: dados.get("phone", ""),
            self.SSN: dados["ssn"],
            self.USERNAME: dados["username"],
            self.PASSWORD: dados["password"],
            self.CONFIRM_PASSWORD: dados["confirm_password"]
        }

        for locator, valor in campos.items():
            self.preencher(locator, valor)

    def clicar_registrar(self):
        self.clicar(self.REGISTER_BUTTON)

    def obter_mensagem_pagina(self):
        return self.driver.find_element(
            By.TAG_NAME, "body"
        ).text

    def obter_mensagem_erro(self):
        return self.obter_texto(self.ERROR_MESSAGE)