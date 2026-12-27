
# language: pt

Funcionalidade: Login
  Como um cliente cadastrado
  Quero acessar minha conta
  Para consultar meus serviços bancários

  Cenário: Login com credenciais válidas
    Dado que estou na página inicial do ParaBank
    Quando informo meu usuário e senha válidos
    E clico em Login
    Então devo acessar minha área bancária

  Esquema do Cenário: Login com credenciais inválidas
    Dado que estou na página inicial do ParaBank
    Quando informo o usuário "<usuario>" e a senha "<senha>"
    E clico em Login
    Então devo visualizar a mensagem "The username and password could not be verified."

    Exemplos:
      | usuario                | senha                |
      | usuario_invalidolalala | senha123             |
      | usuario_teste          | senha_incorretazzzzz |

  Cenário: Login sem preencher as credenciais
    Dado que estou na página inicial do ParaBank
    Quando deixo usuário e senha vazios
    E clico em Login
    Então devo visualizar a mensagem "Please enter a username and password."
