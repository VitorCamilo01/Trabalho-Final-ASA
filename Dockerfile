# Usa uma imagem oficial do Python
FROM python:3.10-slim

# Define o diretório de trabalho
WORKDIR /app

# Instala as dependências
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia todo o código para o contêiner
COPY . .

# O comando padrão (pode ser sobrescrito pelo Kubernetes)
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]