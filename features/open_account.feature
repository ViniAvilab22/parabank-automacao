
# language: pt

Funcionalidade: Abertura de conta bancária
  Como um cliente cadastrado
  Quero abrir uma nova conta
  Para ter mais de uma conta bancária no ParaBank

  Cenário: Abrir uma segunda conta do tipo Savings
    Dado que estou na página de abertura de conta
    Quando seleciono o tipo de conta "SAVINGS"
    E seleciono minha conta existente para depósito
    E solicito a abertura da nova conta
    Então minha nova conta deve ser aberta com sucesso
    E devo visualizar o número da nova conta