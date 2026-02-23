# Image Python légère
FROM python:3.11-slim

# Variables d’environnement
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV POETRY_VERSION=1.7.1

# Installer dépendances système
RUN apt-get update && apt-get install -y \
    curl build-essential \
    && rm -rf /var/lib/apt/lists/*

# Installer Poetry
RUN curl -sSL https://install.python-poetry.org | python3 -

ENV PATH="/root/.local/bin:$PATH"

# Dossier de travail
WORKDIR /app

# Copier seulement les fichiers de dépendances (cache Docker)
COPY pyproject.toml poetry.lock* ./

# Config Poetry pour installer dans le container (pas de venv)
RUN poetry config virtualenvs.create false \
    && poetry install --no-interaction --no-ansi --no-root

# Copier le reste du code
COPY . .

# Exposer le port Flask
EXPOSE 5000

# Commande de lancement (prod simple)
CMD ["poetry", "run", "flask", "run", "--host=0.0.0.0"]