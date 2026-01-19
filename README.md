# Campus Core

Sistema academico simplificado implementado com Django, seguindo Clean Architecture.

## Quick Start

### Opcao 1: Docker (recomendado - nao precisa instalar nada)

```bash
git clone git@github.com:furtado0x/campus_core.git
cd campus_core
make docker-test
```

Ou sem Make:

```bash
docker compose up --build
```

### Opcao 2: Poetry

#### Instalando o Poetry

**Linux/macOS:**
```bash
curl -sSL https://install.python-poetry.org | python3 -
```

**Windows (PowerShell):**
```powershell
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | python -
```

Apos instalar, reinicie o terminal e verifique:
```bash
poetry --version
```

#### Rodando o projeto

```bash
git clone git@github.com:furtado0x/campus_core.git
cd campus_core
make setup   # instala deps + migracoes
make test    # roda testes
```

Ou manualmente:

```bash
poetry install
poetry run python manage.py migrate
poetry run pytest -v
```

## Comandos Disponiveis

```bash
make help
```

| Comando | Descricao |
|---------|-----------|
| **Docker** | |
| `make docker-test` | Roda testes via Docker (sem instalar nada) |
| `make docker-shell` | Abre shell interativo no container |
| `make docker-build` | Builda a imagem Docker |
| **Poetry** | |
| `make install` | Instala dependencias |
| `make test` | Roda todos os testes |
| `make test-v` | Testes com output detalhado |
| `make migrate` | Aplica migracoes |
| `make run` | Servidor de desenvolvimento |
| `make setup` | Setup completo |
| **Outros** | |
| `make clean` | Remove arquivos temporarios |

## Estrutura do Projeto

```
campus_core/
├── academic/
│   ├── domain/           # Regras de dominio
│   │   ├── exceptions.py
│   │   └── value_objects/
│   ├── application/      # Casos de uso
│   │   ├── dtos/
│   │   ├── steps/
│   │   └── use_cases/
│   ├── models.py         # Models Django
│   └── tests/            # Testes (93 testes)
├── config/               # Configuracoes Django
├── Dockerfile
├── docker-compose.yml
├── Makefile
└── pyproject.toml
```

## Testes

O projeto possui **93 testes** cobrindo 100% dos casos de uso:

```bash
# Via Docker
make docker-test

# Via Poetry
make test-v
```

## Tecnologias

- Python 3.14
- Django 5.2
- SQLite
- pytest + pytest-django
- Poetry
- Docker
