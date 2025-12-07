from block import Block


class Blockchain:
    def __init__(self, difficulty=4):
        self.index = 0
        self.difficulty = difficulty
        self.chain = []
        self.chain.append(Block(self.index, 'Genesis Block', '0' * 64, self.difficulty))
    
    def getLastBlock(self):
        return self.chain[-1]
    
    def ajouterBlock(self, transaction):
        self.index += 1
        newBlock = Block(self.index, transaction, self.getLastBlock().hash, self.difficulty)
        self.chain.append(newBlock)
    
    def checkChainValid(self):
        for i in range(1, len(self.chain)):
            currentBlock = self.chain[i]
            previousBlock = self.chain[i - 1]
            
            if currentBlock.hash != currentBlock.calculateHash():
                return False
            if currentBlock.previousHash != previousBlock.hash:
                return False
        
        return True
