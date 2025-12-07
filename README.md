# Blockchain avec Proof-of-Work

Implémentation d'une blockchain fonctionnelle en Python avec mécanisme de Proof-of-Work.

## 📋 Description

Ce projet implémente une blockchain simple mais complète incluant :
- Structure de blocs chaînés
- Mécanisme de Proof-of-Work (PoW)
- Validation de l'intégrité de la chaîne
- Détection de falsification

## 🚀 Installation

```bash
git clone https://github.com/VOTRE_USERNAME/blockchain-python.git
cd blockchain-python
```

Aucune dépendance externe requise (utilise uniquement la bibliothèque standard Python).

## 💻 Utilisation

```bash
python main.py
```

## 📁 Structure du projet

```
Blockchain/
├── block.py          # Classe Block
├── blockchain.py     # Classe Blockchain
├── main.py           # Programme de démonstration
├── rapport_blockchain.tex  # Rapport LaTeX
└── README.md
```

## 🔧 Fonctionnalités

### Classe Block
- Calcul de hash SHA-256
- Minage avec Proof-of-Work
- Validation du nonce

### Classe Blockchain
- Création du Genesis Block
- Ajout de nouveaux blocs
- Vérification de l'intégrité de la chaîne

## 📊 Exemple de sortie

```
Ajout de blocs...

=== BLOCKCHAIN ===

Block #0
Timestamp: 2024-01-15 10:30:45.123456
Difficulty: 4
Nonce: 12345
Transaction: Genesis Block
Previous Hash: 0000000000000000000000000000000000000000000000000000000000000000
Hash: 0000a1b2c3d4e5f6...
```

## 🔒 Sécurité

- **Immutabilité** : Toute modification invalide le hash
- **Chaînage cryptographique** : Modification détectée instantanément
- **Proof-of-Work** : Coût computationnel pour créer des blocs

## 👤 Auteur

**Youssef LOUZI**

## 📄 Licence

Ce projet est libre d'utilisation à des fins éducatives.
