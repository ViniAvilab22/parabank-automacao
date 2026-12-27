
import logging

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.register_page import RegisterPage
from utils.test_data import dados_cadastro


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%H:%M:%S"
)

logger = logging.getLogger("ParaBank")


def before_all(context):
    options = Options()
    options.add_argument("--start-maximized")

    context.driver = webdriver.Chrome(options=options)


def before_scenario(context, scenario):
    context.driver.delete_all_cookies()

    cenarios_com_usuario_novo = [
        "Login com credenciais válidas",
        "Abrir uma segunda conta do tipo Savings",
        "Transferir dinheiro entre duas contas",
        "Transferir valor válido entre contas",
        "Tentar transferir valores inválidos",
        "Tentar transferir sem preencher os campos obrigatórios"
    ]

    if any(
        scenario.name.startswith(nome)
        for nome in cenarios_com_usuario_novo
    ):
        dados = dados_cadastro()

        register_page = RegisterPage(context.driver)
        register_page.acessar_pagina()
        register_page.preencher_cadastro(dados)
        register_page.clicar_registrar()

        texto = register_page.obter_mensagem_pagina()

        assert "Your account was created successfully" in texto, (
            f"Falha ao preparar usuário: {texto}"
        )

        context.usuario = dados["username"]
        context.senha = dados["password"]

        logger.info("Usuário de teste criado com sucesso!")
        logger.info(f"Login: {context.usuario}")
        logger.info(f"Senha: {context.senha}")

        if scenario.name == "Login com credenciais válidas":
            context.driver.delete_all_cookies()


def after_all(context):
    if hasattr(context, "driver"):
        context.driver.quit()

