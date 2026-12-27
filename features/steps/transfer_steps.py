
from behave import given, when, then
from pages.open_account_page import OpenAccountPage
from pages.transfer_page import TransferPage


@given("que estou autenticado no ParaBank")
def step_autenticado(context):
    assert context.usuario, "Usuário não foi preparado."
    assert context.senha, "Senha não foi preparada."


@given("possuo duas contas disponíveis")
def step_preparar_duas_contas(context):
    context.open_account_page = OpenAccountPage(context.driver)
    context.open_account_page.acessar_pagina()


    contas = context.open_account_page.obter_contas_disponiveis()
    context.conta_origem = contas[0]
    

    context.open_account_page.selecionar_tipo_conta("SAVINGS")
    context.open_account_page.selecionar_conta_origem(
        context.conta_origem
    )
    context.open_account_page.clicar_abrir_conta()

    context.conta_destino = (
        context.open_account_page.obter_numero_nova_conta()
    )
    assert context.conta_destino, "A segunda conta não foi criada."

    context.transfer_page = TransferPage(context.driver)
    context.transfer_page.acessar_accounts_overview()

    context.saldos_antes = context.transfer_page.obter_saldos_contas()
    


@when("realizo uma transferência de valor válido")
def step_realizar_transferencia(context):
    context.transfer_page = TransferPage(context.driver)
    context.transfer_page.acessar_pagina()

    context.transfer_page.realizar_transferencia(
        valor="50",
        origem=context.conta_origem,
        destino=context.conta_destino
    )


@then("a transferência deve ser concluída com sucesso")
def step_validar_transferencia(context):
    mensagem = context.transfer_page.obter_resultado()

    assert "Transfer Complete!" in mensagem, (
        f"Transferência não concluída: {mensagem}"
    )


@then("devo visualizar os dados da transferência")
def step_validar_dados_transferencia(context):
    dados = context.transfer_page.obter_dados_transferencia()

    assert dados["valor"] == "$50.00", (
        f"Valor inesperado: {dados['valor']}"
    )

    assert dados["origem"] == context.conta_origem, (
        f"Conta de origem inesperada: {dados['origem']}"
    )

    assert dados["destino"] == context.conta_destino, (
        f"Conta de destino inesperada: {dados['destino']}"
    )

    print("\n--- Dados da transferência ---")
    print(f"Conta de origem: {dados['origem']}")
    print(f"Conta de destino: {dados['destino']}")
    print(f"Valor transferido: {dados['valor']}")

# mudar de valor estático para parametrizavel
@then("os saldos das contas devem ser atualizados")
def step_validar_saldos(context):
    context.transfer_page.acessar_accounts_overview()

    saldos_depois = context.transfer_page.obter_saldos_contas()

    saldo_origem_antes = float(
        context.saldos_antes[context.conta_origem].replace("$", "").replace(",", "")
    )
    saldo_destino_antes = float(
        context.saldos_antes[context.conta_destino].replace("$", "").replace(",", "")
    )

    saldo_origem_depois = float(
        saldos_depois[context.conta_origem].replace("$", "").replace(",", "")
    )
    saldo_destino_depois = float(
        saldos_depois[context.conta_destino].replace("$", "").replace(",", "")
    )

    assert saldo_origem_depois == saldo_origem_antes - 50, (
        f"Saldo da origem incorreto. Antes: {saldo_origem_antes}, "
        f"Depois: {saldo_origem_depois}"
    )

    assert saldo_destino_depois == saldo_destino_antes + 50, (
        f"Saldo do destino incorreto. Antes: {saldo_destino_antes}, "
        f"Depois: {saldo_destino_depois}"
    )

    print("\n--- Validação dos saldos ---")
    print(f"Origem: ${saldo_origem_antes:.2f} -> ${saldo_origem_depois:.2f}")
    print(f"Destino: ${saldo_destino_antes:.2f} -> ${saldo_destino_depois:.2f}")
    
    
    assert context.conta_origem in context.saldos_antes
    assert context.conta_destino in context.saldos_antes
    

@when('tento transferir o valor "{valor}"')
def step_tentar_transferir_valor(context, valor):
    context.transfer_page = TransferPage(context.driver)
    context.transfer_page.acessar_pagina()

    context.transfer_page.realizar_transferencia(
        valor=valor,
        origem=context.conta_origem,
        destino=context.conta_destino
    )


@when("tento realizar uma transferência sem informar os campos obrigatórios")
def step_transferencia_sem_campos(context):
    context.transfer_page = TransferPage(context.driver)
    context.transfer_page.tentar_transferencia_sem_campos()


@then("a transferência deve ser rejeitada")
def step_validar_rejeicao(context):
    context.estado_transferencia = (
        context.transfer_page.obter_estado_transferencia()
    )

    assert context.estado_transferencia["status"] == "erro", (
        "DEFECT: O ParaBank aceitou uma transferência inválida. "
        f"Mensagem apresentada: {context.estado_transferencia['mensagem']}"
    )


@then("os saldos das contas devem permanecer inalterados")
def step_validar_saldos_inalterados(context):
    context.transfer_page.acessar_accounts_overview()

    saldos_depois = context.transfer_page.obter_saldos_contas()

    for conta in (context.conta_origem, context.conta_destino):
        saldo_antes = context.saldos_antes[conta]
        saldo_depois = saldos_depois[conta]

        assert saldo_antes == saldo_depois, (
            f"DEFECT: O saldo da conta {conta} foi alterado. "
            f"Antes: {saldo_antes}; Depois: {saldo_depois}"
        )


@then("uma mensagem de validação deve ser apresentada")
def step_validar_mensagem_validacao(context):
    mensagem = context.estado_transferencia["mensagem"]

    assert mensagem.strip(), "Nenhuma mensagem foi apresentada."

    assert "An internal error has occurred" not in mensagem, (
        "DEFECT: A aplicação apresentou um erro interno em vez de "
        f"uma mensagem de validação adequada: {mensagem}"
    )