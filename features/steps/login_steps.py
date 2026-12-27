from behave import given, when, then
from pages.login_page import LoginPage


@given("que estou na página inicial do ParaBank")
def acessar_pagina_inicial(context):
    context.login_page = LoginPage(context.driver)
    context.login_page.acessar_pagina()


@when("informo meu usuário e senha válidos")
def informar_credenciais_validas(context):
    context.login_page.preencher(
        context.login_page.USERNAME,
        context.usuario
    )

    context.login_page.preencher(
        context.login_page.PASSWORD,
        context.senha
    )


@when('informo o usuário "{usuario}" e a senha "{senha}"')
def informar_credenciais(context, usuario, senha):
    context.login_page.preencher(
        context.login_page.USERNAME,
        usuario
    )

    context.login_page.preencher(
        context.login_page.PASSWORD,
        senha
    )


@when("deixo usuário e senha vazios")
def deixar_credenciais_vazias(context):
    pass


@when("clico em Login")
def clicar_login(context):
    context.login_page.clicar(context.login_page.LOGIN_BUTTON)


@then("devo acessar minha área bancária")
def validar_login_sucesso(context):
    texto = context.login_page.obter_mensagem_pagina()

    assert "Accounts Overview" in texto, (
        f"Área bancária não encontrada. Conteúdo: {texto}"
    )


@then('devo visualizar a mensagem "{mensagem}"')
def validar_mensagem_login(context, mensagem):
    texto = context.login_page.obter_mensagem_pagina()

    assert mensagem in texto, (
        f"Mensagem esperada não encontrada: {mensagem}. "
        f"Conteúdo encontrado: {texto}"
    )