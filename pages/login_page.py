
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):

    URL = "https://parabank.parasoft.com/parabank/index.htm"

    USERNAME = (By.NAME, "username")
    PASSWORD = (By.NAME, "password")

    LOGIN_BUTTON = (
        By.CSS_SELECTOR,
        "input[type='submit'][value='Log In']"
    )

    ERROR_MESSAGE = (By.CSS_SELECTOR, "p.error")

    def acessar_pagina(self):
        self.acessar(
            "https://parabank.parasoft.com/parabank/logout.htm"
        )

        self.driver.delete_all_cookies()

        self.acessar(self.URL)

    def realizar_login(self, usuario, senha):
        self.preencher(self.USERNAME, usuario)
        self.preencher(self.PASSWORD, senha)
        self.clicar(self.LOGIN_BUTTON)

    def obter_mensagem_erro(self):
        return self.obter_texto(self.ERROR_MESSAGE)

    def obter_mensagem_pagina(self):
        return self.driver.find_element(
            By.TAG_NAME, "body"
        ).text