FROM python:3.14-rc-slim

WORKDIR /app

# Instala Poetry
RUN pip install poetry && \
    poetry config virtualenvs.create false

# Copia arquivos de dependencias
COPY pyproject.toml poetry.lock ./

# Instala dependencias (--no-root para nao instalar o projeto como pacote)
RUN poetry install --no-interaction --no-ansi --no-root

# Copia o codigo
COPY . .

# Aplica migracoes e roda testes por padrao
CMD ["sh", "-c", "python manage.py migrate --verbosity=0 && pytest -v"]
