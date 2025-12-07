from blockchain import Blockchain

# Créer une blockchain avec difficulté 4
myBlockchain = Blockchain(difficulty=4)

# Ajouter des blocs
print("Ajout de blocs...")
myBlockchain.ajouterBlock("Transaction 1: Youssef -> Abedellah 10 BTC")
myBlockchain.ajouterBlock("Transaction 2: Abdellah -> Mehdi 5 BTC")
myBlockchain.ajouterBlock("Transaction 3: Mehdi -> Youssef 3 BTC")

# Afficher la blockchain
print("\n=== BLOCKCHAIN ===\n")
for block in myBlockchain.chain:
    print(block)
    print("\n" + "-"*50 + "\n")

# Vérifier la validité
print(f"Blockchain valide: {myBlockchain.checkChainValid()}")

# Tester la falsification
print("\n=== TEST DE FALSIFICATION ===")
myBlockchain.chain[1].transaction = "Transaction falsifiée"
print(f"Blockchain valide après falsification: {myBlockchain.checkChainValid()}")
