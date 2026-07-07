# Optimisation et Performance du Modèle RPDQ

## 1. Paramètres Clés
- Algorithmes Tier1 : Kyber768, Dilithium3 → priorité faible latence
- Algorithmes Tier2/3 → sécurité + résilience
- Fragmentation Shamir : ajuster `threshold` selon tolérance aux pannes

## 2. Recommandations
- Activer compilation optimisée GCC (`-O3 -march=native`)
- Utiliser SIMD pour Kyber et Dilithium (AVX2/AVX-512)
- Limiter logging en production pour réduire overhead
- Sur IoT contraint (<512Ko RAM) : désactiver Tier3 ou optimiser fragments

## 3. Monitoring
- Mesurer temps de signature et encapsulation
- Vérifier latence réseau pour quorum distribué
- Ajuster nombre de fragments et seuil Shamir selon SLA
