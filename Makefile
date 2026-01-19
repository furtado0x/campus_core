.PHONY: install test migrate run clean help docker-test docker-build docker-shell

help:
	@echo "Comandos disponiveis:"
	@echo ""
	@echo "  Com Poetry:"
	@echo "    make install    - Instala dependencias"
	@echo "    make test       - Roda todos os testes"
	@echo "    make test-v     - Testes com output detalhado"
	@echo "    make migrate    - Aplica migracoes"
	@echo "    make run        - Servidor de desenvolvimento"
	@echo "    make setup      - Setup completo (install + migrate)"
	@echo ""
	@echo "  Com Docker:"
	@echo "    make docker-test  - Roda testes via Docker (nao precisa instalar nada)"
	@echo "    make docker-shell - Abre shell interativo no container"
	@echo "    make docker-build - Builda a imagem Docker"
	@echo ""
	@echo "  Outros:"
	@echo "    make clean      - Remove arquivos temporarios"
	@echo ""

# === COMANDOS COM POETRY ===

install:
	@echo "Instalando dependencias..."
	poetry install

migrate:
	@echo "Aplicando migracoes..."
	poetry run python manage.py migrate

test:
	@echo "Rodando testes..."
	poetry run pytest

test-v:
	@echo "Rodando testes (verbose)..."
	poetry run pytest -v

run:
	@echo "Iniciando servidor..."
	poetry run python manage.py runserver

setup: install migrate
	@echo ""
	@echo "Setup completo! Rode 'make test' para executar os testes."

# === COMANDOS COM DOCKER ===

docker-build:
	@echo "Buildando imagem Docker..."
	docker build -t campus-core .

docker-test:
	@echo "Rodando testes via Docker..."
	docker compose up --build --abort-on-container-exit

docker-shell:
	@echo "Abrindo shell no container..."
	docker compose run --rm app bash

# === LIMPEZA ===

clean:
	@echo "Limpando arquivos temporarios..."
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	rm -f db.sqlite3
