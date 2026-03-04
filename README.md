# FastAPI Zero

Boilerplate para projetos FastAPI com Poetry, Ruff, Pytest e Taskipy.

## Requisitos

- Python 3.13+
- Poetry 2.0+

## Instalação do Poetry

Se você ainda não tem o Poetry instalado:

```bash
# Windows (PowerShell)
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | python -

# Linux/macOS
curl -sSL https://install.python-poetry.org | python3 -
```

### Instalando o Plugin Shell do Poetry

O plugin shell permite ativar o ambiente virtual do projeto de forma simples:

```bash
poetry self add poetry-plugin-shell
```

## Configuração do Projeto

1. Clone o repositório:

```bash
git clone <url-do-repositorio>
cd fastapi_zero
```

2. Instale as dependências:

```bash
poetry install
```

3. Ative o ambiente virtual:

```bash
poetry shell
```

## Executando o Projeto

Com o ambiente virtual ativado, execute:

```bash
task run
```

O servidor será iniciado em modo de desenvolvimento em `http://127.0.0.1:8000`.

## Comandos Disponíveis (Taskipy)

| Comando | Descrição |
|---------|-----------|
| `task run` | Inicia o servidor FastAPI em modo de desenvolvimento |
| `task lint` | Executa o Ruff para verificar erros de lint (inclui typos) |
| `task format` | Formata o código com Ruff (inclui fix automático) |
| `task test` | Executa os testes com pytest e cobertura |

## Estrutura do Projeto

```
fastapi_zero/
├── fastapi_zero/
│   ├── __init__.py
│   └── app.py          # Aplicação FastAPI
├── tests/
│   └── __init__.py
├── pyproject.toml      # Configuração do projeto e dependências
└── README.md
```

## Gerenciando Dependências com Poetry

### Adicionar dependência de produção

```bash
poetry add <pacote>
```

Exemplo:

```bash
poetry add sqlalchemy
```

### Adicionar dependência de desenvolvimento

Use a flag `--group dev` para dependências que não devem ir para produção (testes, linters, formatters, etc.):

```bash
poetry add --group dev <pacote>
```

Exemplo:

```bash
poetry add --group dev pytest-asyncio
```

### Remover dependência

```bash
poetry remove <pacote>
```

### Atualizar dependências

```bash
# Atualizar todas
poetry update

# Atualizar uma específica
poetry update <pacote>
```

### Boas Práticas

- **Dependências de produção**: Apenas o necessário para a aplicação rodar (FastAPI, SQLAlchemy, etc.)
- **Dependências de desenvolvimento**: Ferramentas de teste, lint, formatação (pytest, ruff, taskipy, etc.)
- Sempre commite o `poetry.lock` para garantir builds reproduzíveis

## Ferramentas Incluídas

- **FastAPI**: Framework web moderno e rápido
- **Ruff**: Linter e formatter extremamente rápido
- **Pytest**: Framework de testes com cobertura
- **Taskipy**: Task runner para simplificar comandos
- **Typos**: Verificador de erros de digitação
