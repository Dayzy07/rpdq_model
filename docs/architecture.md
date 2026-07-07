# Architecture du Modèle RPDQ

## 1. Vue Globale
Le modèle RPDQ repose sur une architecture distribuée multi-algorithmes et multi-niveaux (tiers) :
- **Tier 1 : Algorithmes principaux** (Kyber768, Dilithium3)
- **Tier 2 : Algorithmes de secours** (SPHINCS+-SHA256-128f)
- **Tier 3 : Algorithmes de dernier recours** (Classic-McEliece-348864)

Les fragments Shamir sont distribués sur plusieurs nœuds pour garantir résilience et souveraineté numérique.

## 2. Composants Principaux
- **MultiHybridManager** : Gestion de la combinaison simultanée d’algorithmes PQC
- **FallbackManager** : Basculement automatique en cas de défaillance
- **ShamirSecretSharing** : Fragmentation et reconstruction de secrets
- **QuorumManager** : Validation distribuée et contrôle d’accès

## 3. Flux de données
1. Génération de clés par `rpdq_multi_hybrid.py`
2. Encapsulation multi-algorithmes
3. Fragmentation des secrets avec `rpdq_shamir.py`
4. Transmission via infrastructure distribuée
5. Validation et reconstruction par quorum MPC

## 4. Diagrammes
Les diagrammes détaillés se trouvent dans `docs/diagrams/architecture_complete.dot` et peuvent être générés en SVG via Graphviz.
