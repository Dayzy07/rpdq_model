# RPDQ: Distributed Post-Quantum Resilience Model

RPDQ is a **distributed multi-algorithm post-quantum resilience model**,  
developed as part of the **Master 2 SIR at UCAD (2024–2025)** by  
**Kamardine Elfatahou Soudaisse**.


⚠️ **Important Notice**

This public repository provides a **simulation-level and architectural implementation** of the RPDQ / DPQR model.

The experimental results reported in the associated IEEE conference paper were obtained using a **separate prototype integrating the Open Quantum Safe (liboqs) library**, executed in a controlled environment.  
That experimental prototype is **not yet publicly released**.

This repository focuses on validating:  
- the architectural design of the model,  
- resilience mechanisms (fallback, quorum),  
- distributed logic and orchestration,  
- performance trends through simulation.  

This is **not a cryptographic implementation intended for production at the moment**.

---

## Fonctionnalités du modèle

- **Hybridation post-quantique (conceptuelle / simulée)**  
  Modélisation de la combinaison de plusieurs familles cryptographiques (lattice-based, hash-based, code-based).

- **Fallback automatique à trois niveaux**  
  Continuité de service en cas de défaillance d’un mécanisme primaire.

- **Fragmentation Shamir (t, n)**  
  Distribution de secrets pour éliminer les Single Points of Failure (SPOF).

- **Gouvernance distribuée**  
  Quorum et logique de décision collective.

- **Benchmark et analyse**  
  Notebooks Jupyter pour l’analyse comparative et la visualisation des résultats.

---

## Installation rapide

### Méthode : Pip
```bash
git clone https://github.com/Dayzy07/rpdq-model.git
cd rpdq-model
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install -e .
