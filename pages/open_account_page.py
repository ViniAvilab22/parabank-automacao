from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class OpenAccountPage(BasePage):

    URL = "https://parabank.parasoft.com/parabank/openaccount.htm"

    ACCOUNT_TYPE = (By.ID, "type")
    FROM_ACCOUNT = (By.ID, "fromAccountId")

    OPEN_ACCOUNT_BUTTON = (
        By.CSS_SELECTOR,
        "input[type='button']"
    )

    SUCCESS_MESSAGE = (By.ID, "openAccountResult")
    NEW_ACCOUNT_ID = (By.ID, "newAccountId")
    ERROR_MESSAGE = (By.ID, "openAccountError")

    def acessar_pagina(self):
        self.acessar(self.URL)

    def aguardar_contas_carregarem(self):
        self.wait.until(
            lambda driver: len(
                Select(
                    driver.find_element(*self.FROM_ACCOUNT)
                ).options
            ) > 0
        )

    def selecionar_tipo_conta(self, tipo):
        elemento = self.wait.until(
            EC.visibility_of_element_located(self.ACCOUNT_TYPE)
        )
        Select(elemento).select_by_visible_text(tipo)

    def selecionar_conta_origem(self, conta):
        elemento = self.wait.until(
            EC.visibility_of_element_located(self.FROM_ACCOUNT)
        )
        Select(elemento).select_by_visible_text(str(conta))

    def clicar_abrir_conta(self):
        self.clicar(self.OPEN_ACCOUNT_BUTTON)

    def obter_numero_nova_conta(self):
        self.wait.until(
            EC.visibility_of_element_located(self.SUCCESS_MESSAGE)
        )
        return self.obter_texto(self.NEW_ACCOUNT_ID)


    def obter_contas_disponiveis(self):
        self.aguardar_contas_carregarem()

        elemento = self.wait.until(
            EC.visibility_of_element_located(self.FROM_ACCOUNT)
        )

        contas = [
            opcao.text
            for opcao in Select(elemento).options
        ]

        if len(contas) != 1:
            raise AssertionError(
                f"Esperada exatamente uma conta inicial, "
                f"mas foram encontradas {len(contas)}: {contas}"
            )

        return contas



    def obter_mensagem_erro(self):
        self.wait.until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)
        )
        return self.obter_texto(self.ERROR_MESSAGE)

