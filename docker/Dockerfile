# Image de base officielle Ubuntu (recommandée pour liboqs)
FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

# Dépendances système
RUN apt-get update && apt-get install -y \
    build-essential \
    cmake \
    git \
    curl \
    libssl-dev \
    python3.10 \
    python3.10-venv \
    python3-pip \
    liboqs-dev \
    && rm -rf /var/lib/apt/lists/*

# Définir Python par défaut
RUN ln -s /usr/bin/python3.10 /usr/bin/python

# Créer utilisateur non-root (bonne pratique sécurité)
RUN useradd -ms /bin/bash rpdq
USER rpdq
WORKDIR /home/rpdq

# Copier le projet
COPY --chown=rpdq:rpdq . /home/rpdq/rpdq-model
WORKDIR /home/rpdq/rpdq-model

# Environnement virtuel
RUN python -m venv venv
ENV PATH="/home/rpdq/rpdq-model/venv/bin:$PATH"

# Installer dépendances Python
RUN pip install --upgrade pip \
    && pip install -r requirements.txt \
    && pip install -e .

# Commande par défaut
CMD ["python", "examples/simple_handshake.py"]
