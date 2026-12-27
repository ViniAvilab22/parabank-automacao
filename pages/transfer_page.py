
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class TransferPage(BasePage):

    URL = "https://parabank.parasoft.com/parabank/transfer.htm"

    AMOUNT = (By.ID, "amount")
    FROM_ACCOUNT = (By.ID, "fromAccountId")
    TO_ACCOUNT = (By.ID, "toAccountId")

    TRANSFER_BUTTON = (
        By.CSS_SELECTOR,
        "#transferForm input[type='submit']"
    )

    SUCCESS_MESSAGE = (By.ID, "showResult")
    ERROR_MESSAGE = (By.ID, "showError")

    AMOUNT_RESULT = (By.ID, "amountResult")
    FROM_ACCOUNT_RESULT = (By.ID, "fromAccountIdResult")
    TO_ACCOUNT_RESULT = (By.ID, "toAccountIdResult")

    ACCOUNTS_TABLE = (By.ID, "accountTable")
    ACCOUNT_ROWS = (By.CSS_SELECTOR, "#accountTable tbody tr")

    def acessar_pagina(self):
        self.acessar(self.URL)

    def aguardar_contas_carregarem(self, origem, destino):
        def contas_disponiveis(driver):
            origem_select = Select(
                driver.find_element(*self.FROM_ACCOUNT)
            )
            destino_select = Select(
                driver.find_element(*self.TO_ACCOUNT)
            )

            origens = [opcao.text for opcao in origem_select.options]
            destinos = [opcao.text for opcao in destino_select.options]

            return str(origem) in origens and str(destino) in destinos

        self.wait.until(contas_disponiveis)

    def preencher_valor(self, valor):
        self.preencher(self.AMOUNT, str(valor))

    def selecionar_conta_origem(self, conta):
        elemento = self.wait.until(
            EC.visibility_of_element_located(self.FROM_ACCOUNT)
        )
        Select(elemento).select_by_visible_text(str(conta))

    def selecionar_conta_destino(self, conta):
        elemento = self.wait.until(
            EC.visibility_of_element_located(self.TO_ACCOUNT)
        )
        Select(elemento).select_by_visible_text(str(conta))

    def clicar_transferir(self):
        self.clicar(self.TRANSFER_BUTTON)

    def realizar_transferencia(self, valor, origem, destino):
        self.aguardar_contas_carregarem(origem, destino)
        self.preencher_valor(valor)
        self.selecionar_conta_origem(origem)
        self.selecionar_conta_destino(destino)
        self.clicar_transferir()

    def obter_resultado(self):
        self.wait.until(
            EC.visibility_of_element_located(self.SUCCESS_MESSAGE)
        )
        return self.obter_texto(self.SUCCESS_MESSAGE)

    def obter_erro(self):
        self.wait.until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)
        )
        return self.obter_texto(self.ERROR_MESSAGE)

    def obter_dados_transferencia(self):
        self.wait.until(
            EC.visibility_of_element_located(self.SUCCESS_MESSAGE)
        )

        return {
            "valor": self.obter_texto(self.AMOUNT_RESULT),
            "origem": self.obter_texto(self.FROM_ACCOUNT_RESULT),
            "destino": self.obter_texto(self.TO_ACCOUNT_RESULT)
        }

    def acessar_accounts_overview(self):
        self.acessar("https://parabank.parasoft.com/parabank/overview.htm")

    def obter_saldos_contas(self):
        self.wait.until(
            lambda driver: len(
                driver.find_elements(*self.ACCOUNT_ROWS)
            ) >= 3
        )

        linhas = self.driver.find_elements(*self.ACCOUNT_ROWS)
        saldos = {}

        for linha in linhas:
            colunas = linha.find_elements(By.TAG_NAME, "td")

            if len(colunas) == 3:
                link_conta = colunas[0].find_elements(By.TAG_NAME, "a")

                if link_conta:
                    conta = link_conta[0].text.strip()
                    saldo = colunas[1].text.strip()
                    saldos[conta] = saldo

        return saldos
    

    def obter_estado_transferencia(self):
        self.wait.until(
            lambda driver: (
                driver.find_element(*self.SUCCESS_MESSAGE).is_displayed()
                or driver.find_element(*self.ERROR_MESSAGE).is_displayed()
            )
        )

        sucesso = self.driver.find_element(*self.SUCCESS_MESSAGE)
        erro = self.driver.find_element(*self.ERROR_MESSAGE)

        if sucesso.is_displayed():
            return {
                "status": "sucesso",
                "mensagem": sucesso.text
            }

        return {
            "status": "erro",
            "mensagem": erro.text
        }
        
    def tentar_transferencia_sem_campos(self):
        self.acessar_pagina()
        self.clicar_transferir()