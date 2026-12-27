
# language: pt

Funcionalidade: Registro de usuário
  Como um novo cliente
  Quero realizar meu cadastro no ParaBank
  Para que eu possa acessar os serviços bancários

  Cenário: Registrar usuário com dados válidos
    Dado que estou na página de registro
    Quando preencho todos os campos obrigatórios com dados válidos
    E envio o formulário de registro
    Então minha conta deve ser criada com sucesso
    E devo ser autenticado automaticamente

 Cenário: Tentar registrar usuário sem preencher campos obrigatórios
    Dado que estou na página de registro
    Quando deixo os campos obrigatórios vazios
    E envio o formulário de registro
    Então devo visualizar as mensagens de obrigatoriedade dos campos

  Cenário: Registrar usuário sem informar telefone
    Dado que estou na página de registro
    Quando preencho todos os campos obrigatórios exceto telefone
    E envio o formulário de registro
    Então minha conta deve ser criada com sucesso

  Cenário: Tentar registrar usuário com senhas diferentes
    Dado que estou na página de registro
    Quando preencho o formulário com senhas diferentes
    E envio o formulário de registro
    Então devo visualizar a mensagem de divergência das senhas
