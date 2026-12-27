from behave import given, when, then

from pages.open_account_page import OpenAccountPage


@given("que estou na página de abertura de conta")
def step_acessar_abertura_conta(context):
    context.open_account_page = OpenAccountPage(context.driver)
    context.open_account_page.acessar_pagina()


@when('seleciono o tipo de conta "{tipo}"')
def step_selecionar_tipo_conta(context, tipo):
    context.open_account_page.selecionar_tipo_conta(tipo)


@when("seleciono minha conta existente para depósito")
def step_selecionar_conta_origem(context):
    contas = context.open_account_page.obter_contas_disponiveis()

    assert contas, "Nenhuma conta disponível para depósito."

    context.conta_origem = contas[0]

    context.open_account_page.selecionar_conta_origem(
        context.conta_origem
    )


@when("solicito a abertura da nova conta")
def step_solicitar_abertura(context):
    context.open_account_page.clicar_abrir_conta()


@then("minha nova conta deve ser aberta com sucesso")
def step_validar_abertura(context):
    context.numero_nova_conta = (
        context.open_account_page.obter_numero_nova_conta()
    )

    assert context.numero_nova_conta, (
        "O número da nova conta não foi apresentado."
    )


@then("devo visualizar o número da nova conta")
def step_validar_numero_conta(context):
    assert context.numero_nova_conta, (
        "Número da nova conta não foi armazenado."
    )

    print(f"\nNova conta criada: {context.numero_nova_conta}")