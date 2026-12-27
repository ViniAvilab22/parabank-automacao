from behave import given, when, then
from pages.register_page import RegisterPage
from utils.test_data import dados_cadastro


@given("que estou na página de registro")
def acessar_pagina_registro(context):
    context.register_page = RegisterPage(context.driver)
    context.register_page.acessar_pagina()


@when("preencho todos os campos obrigatórios com dados válidos")
def preencher_dados_validos(context):
    context.dados = dados_cadastro()
    context.register_page.preencher_cadastro(context.dados)
    context.usuario_cadastrado = context.dados


@when("envio o formulário de registro")
def enviar_formulario(context):
    context.register_page.clicar_registrar()


@then("minha conta deve ser criada com sucesso")
def validar_cadastro(context):
    texto = context.register_page.obter_mensagem_pagina()
    assert "Your account was created successfully" in texto, (
        f"Cadastro não confirmado. Conteúdo encontrado: {texto}"
    )


@then("devo ser autenticado automaticamente")
def validar_login_automatico(context):
    texto = context.register_page.obter_mensagem_pagina()
    assert "Welcome" in texto, (
        f"Autenticação automática não confirmada. Conteúdo: {texto}"
    )

@when("deixo os campos obrigatórios vazios")
def deixar_campos_vazios(context):
    pass

@then("devo visualizar as mensagens de obrigatoriedade dos campos")
def validar_campos_obrigatorios(context):
    texto = context.register_page.obter_mensagem_pagina()

    mensagens = [
        "First name is required.",
        "Last name is required.",
        "Address is required.",
        "City is required.",
        "State is required.",
        "Zip Code is required.",
        "Social Security Number is required.",
        "Username is required.",
        "Password is required.",
        "Password confirmation is required."
    ]

    for mensagem in mensagens:
        assert mensagem in texto, (
            f"Mensagem de validação não encontrada: {mensagem}"
        )


@then("devo visualizar a mensagem de divergência das senhas")
def validar_senhas_diferentes(context):
    texto = context.register_page.obter_mensagem_pagina()

    assert "Passwords did not match." in texto, (
        "Mensagem de divergência das senhas não encontrada."
    )


@when("preencho todos os campos obrigatórios exceto telefone")
def preencher_sem_telefone(context):
    context.dados = dados_cadastro()
    context.dados["phone"] = ""
    context.register_page.preencher_cadastro(context.dados)


@when("preencho o formulário com senhas diferentes")
def preencher_senhas_diferentes(context):
    context.dados = dados_cadastro()
    context.dados["confirm_password"] = "SenhaDiferente123"
    context.register_page.preencher_cadastro(context.dados)