# Guide de Déploiement du Modèle RPDQ

## 1. Prérequis
- OS : Ubuntu 22.04 LTS / Debian 12 / macOS 13+ / Windows 11 (WSL2)
- Python 3.10+
- liboqs 0.11.0+
- OpenSSL 3.0+

## 2. Installation Rapide
1. Cloner le dépôt
```bash
git clone https://github.com/Dayzy07/rpdq_model.
git
cd rpdq-model

# Guide de Déploiement RPDQ

Ce document décrit les étapes nécessaires pour installer, configurer et déployer le modèle RPDQ (Resilience Post-Quantum Distributed) en environnement de production ou de test.

---

## 1. Prérequis Système

### 1.1 Systèmes d'Exploitation Supportés
- **Linux** : Ubuntu 22.04 LTS / 24.04 LTS (recommandé), Debian 12 Bookworm
- **macOS** : 13+ (Ventura, Sonoma)
- **Windows** : 11 (via WSL2 recommandé)

### 1.2 Dépendances Système
- **Linux/Debian** :
```bash
sudo apt update
sudo apt install -y build-essential cmake git libssl-dev python3.10 python3-pip liboqs-dev
