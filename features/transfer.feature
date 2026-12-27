
# language: pt

Funcionalidade: Transferência de fundos
  Como um cliente autenticado
  Quero transferir dinheiro entre minhas contas
  Para movimentar meus fundos

  Cenário: Transferir valor válido entre contas
    Dado que estou autenticado no ParaBank
    E possuo duas contas disponíveis
    Quando realizo uma transferência de valor válido
    Então a transferência deve ser concluída com sucesso
    E os saldos das contas devem ser atualizados

  Esquema do Cenário: Tentar transferir valores inválidos
    Dado que estou autenticado no ParaBank
    E possuo duas contas disponíveis
    Quando tento transferir o valor "<valor>"
    Então a transferência deve ser rejeitada
    E os saldos das contas devem permanecer inalterados

    Exemplos:
      | valor       |
      | 0           |
      | -100        |
      | 5000000000  |

  Cenário: Tentar transferir sem preencher os campos obrigatórios
    Dado que estou autenticado no ParaBank
    Quando tento realizar uma transferência sem informar os campos obrigatórios
    Então a transferência deve ser rejeitada
    E uma mensagem de validação deve ser apresentada
