# ParaBank - Test Automation

## Sobre o projeto

Projeto de automação de testes desenvolvido como parte de um desafio técnico para a posição de Developer Analyst - QA.

O objetivo é automatizar cenários de teste da aplicação ParaBank, utilizando BDD com Behave e Selenium WebDriver, aplicando boas práticas de organização e manutenção de código.

## Tecnologias utilizadas

- Python 3.13
- Behave
- Selenium WebDriver
- Gherkin
- Git e GitHub

## Funcionalidades cobertas

- Registro de usuário
- Login
- Abertura de conta
- Transferência de fundos

## Defeitos identificados durante os testes

Os seguintes comportamentos foram identificados durante os testes automatizados e exploratórios no ambiente público de demonstração do ParaBank.

### DEF-001 — Autenticação permite acesso com credenciais inválidas

**Severidade sugerida:** Alta

**Descrição:** O sistema permite acesso à área bancária mesmo quando são informados usuários e senhas aleatórios.

**Resultado esperado:** O sistema deve rejeitar credenciais inválidas e apresentar uma mensagem de erro.

**Resultado obtido:** O sistema permite o acesso e redireciona o usuário para a página Accounts Overview.

**Evidência:** Comportamento reproduzido em janela anônima, inclusive após realizar logout e repetir o procedimento com credenciais aleatórias.

### DEF-002 — Sistema aceita transferência de valor zero

**Severidade sugerida:** Média

**Descrição:** A aplicação permite realizar transferências informando o valor zero.

**Resultado esperado:** O sistema deve rejeitar transferências com valores iguais a zero.

**Resultado obtido:** A transferência é concluída com sucesso, mesmo com valor de $0.00.

### DEF-003 — Sistema aceita transferência de valor negativo

**Severidade sugerida:** Alta

**Descrição:** A aplicação permite realizar transferências utilizando valores negativos.

**Resultado esperado:** O sistema deve rejeitar valores negativos.

**Resultado obtido:** A transferência é concluída com sucesso, aceitando o valor de -$100.00.

### DEF-004 — Sistema permite transferência acima do saldo disponível

**Severidade sugerida:** Alta

**Descrição:** A aplicação permite realizar transferências mesmo quando o valor informado supera o saldo disponível na conta de origem.

**Resultado esperado:** O sistema deve impedir transferências superiores ao saldo disponível.

**Resultado obtido:** A transferência de $500.00 foi concluída com sucesso, mesmo sem saldo suficiente.

### DEF-005 — Erro interno ao realizar transferência sem preencher campos obrigatórios

**Severidade sugerida:** Média

**Descrição:** Ao tentar realizar uma transferência sem preencher os campos obrigatórios, a aplicação apresenta um erro interno.

**Resultado esperado:** O sistema deve apresentar mensagens de validação orientando o usuário a preencher os campos obrigatórios.

**Resultado obtido:** A aplicação apresenta a mensagem "An internal error has occurred and has been logged."

## Estrutura do projeto

```text
parabank-automacao/
├── features/
│   ├── steps/
│   │   ├── login_steps.py
│   │   ├── register_steps.py
│   │   ├── transfer_steps.py
│   │   └── open_account_steps.py
│   ├── environment.py
│   ├── login.feature
│   ├── register.feature
│   ├── transfer.feature
│   └── open_account.feature
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   ├── register_page.py
│   ├── transfer_page.py
│   └── open_account_page.py
├── utils/
│   └── test_data.py
├── evidences/
├── requirements.txt
└── README.md
```

## Pré-requisitos

- Python 3.13 ou superior
- Google Chrome
- Git

## Instalação

Clone o repositório:

```bash
git clone https://github.com/ViniAvilab22/parabank-automacao.git
cd parabank-automacao
```

Crie o ambiente virtual:

```bash
py -m venv .venv
```

Ative no Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Execução dos testes

Para executar todos os cenários:

```bash
behave --no-capture
```

Para executar uma funcionalidade específica:

```bash
behave features/register.feature --no-capture
```

## Evidências

As evidências de execução dos testes podem ser armazenadas na pasta `evidences/`.

## Autor

Vinicius