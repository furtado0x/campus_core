#!/bin/bash

set -e

echo "=========================================="
echo "  Campus Core - Setup e Testes"
echo "=========================================="
echo ""

# Cores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Funcao para printar status
print_status() {
    echo -e "${GREEN}[OK]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERRO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[AVISO]${NC} $1"
}

# Verifica se Poetry esta instalado
if ! command -v poetry &> /dev/null; then
    print_error "Poetry nao encontrado!"
    echo ""
    echo "Instale o Poetry com:"
    echo "  curl -sSL https://install.python-poetry.org | python3 -"
    echo ""
    echo "Ou visite: https://python-poetry.org/docs/#installation"
    exit 1
fi

print_status "Poetry encontrado"

# Verifica versao do Python
PYTHON_VERSION=$(python3 --version 2>&1 | grep -oP '\d+\.\d+')
REQUIRED_VERSION="3.14"

echo "Python detectado: $PYTHON_VERSION (requerido: $REQUIRED_VERSION+)"

# Instala dependencias
echo ""
echo "Instalando dependencias..."
poetry install
print_status "Dependencias instaladas"

# Aplica migracoes
echo ""
echo "Aplicando migracoes..."
poetry run python manage.py migrate --verbosity=0
print_status "Migracoes aplicadas"

# Roda testes
echo ""
echo "=========================================="
echo "  Rodando Testes"
echo "=========================================="
echo ""

poetry run pytest -v

echo ""
echo "=========================================="
echo -e "  ${GREEN}Setup completo!${NC}"
echo "=========================================="
echo ""
echo "Comandos uteis:"
echo "  make test     - Rodar testes"
echo "  make test-v   - Rodar testes (verbose)"
echo "  make run      - Iniciar servidor"
echo ""
