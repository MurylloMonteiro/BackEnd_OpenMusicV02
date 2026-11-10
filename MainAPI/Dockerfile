FROM python:3.12-slim

# Evita arquivos .pyc, deixa os logs saírem na hora
# e permite importar "openMusic" a partir de /app/src
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src

WORKDIR /app

# Dependências primeiro (aproveita o cache)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Código da aplicação
COPY . .

# Usuário sem privilégios
RUN useradd -m appuser
USER appuser

EXPOSE 8000

CMD ["uvicorn", "openMusic.main:app", "--host", "0.0.0.0", "--port", "8000"]