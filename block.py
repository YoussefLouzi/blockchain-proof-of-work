import hashlib
import json
from datetime import datetime


class Block:
    def __init__(self, index, transaction, previousHash, difficulty):
        self.index = index
        self.transaction = transaction
        self.previousHash = previousHash
        self.difficulty = difficulty
        self.timestamp = datetime.now()
        self.nonce = 0
        self.hash = self.mineBlock()
    
    def __str__(self):
        return f"Block #{self.index}\nTimestamp: {self.timestamp}\nDifficulty: {self.difficulty}\nNonce: {self.nonce}\nTransaction: {self.transaction}\nPrevious Hash: {self.previousHash}\nHash: {self.hash}"
    
    def calculateHash(self):
        transaction_str = json.dumps(self.transaction, sort_keys=True)
        timestamp_str = self.timestamp.isoformat()
        block_string = f"{self.index}{transaction_str}{self.previousHash}{timestamp_str}{self.nonce}"
        return hashlib.sha256(block_string.encode()).hexdigest()
    
    def mineBlock(self):
        target = "0" * self.difficulty
        hash_result = self.calculateHash()
        while not hash_result.startswith(target):
            self.nonce += 1
            hash_result = self.calculateHash()
        return hash_result
