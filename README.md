
# ParaBank - Test Automation

## Sobre o projeto

Projeto de automação de testes desenvolvido como parte de um desafio técnico para a posição de Developer Analyst - QA.

O objetivo é automatizar cenários de teste da aplicação ParaBank, utilizando BDD e Selenium WebDriver.

## Tecnologias utilizadas

- Python 3.13
- Behave
- Selenium WebDriver
- Gherkin
- Git e GitHub

## Funcionalidades cobertas

- Registro de usuário
- Login
- Transferência de fundos

## Estrutura do projeto

```text
parabank-automacao/
├── features/
│   ├── steps/
│   ├── environment.py
│   ├── login.feature
│   ├── register.feature
│   └── transfer.feature
├── pages/
├── utils/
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
git clone URL_DO_REPOSITORIO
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
behave
```

Para executar uma funcionalidade específica:

```bash
behave features/register.feature
```

## Evidências

As evidências de execução serão armazenadas na pasta `evidences/`.

## Autor

Vinicius
