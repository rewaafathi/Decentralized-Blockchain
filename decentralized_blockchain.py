import hashlib
import time
import json
from typing import List

class Block:
    def __init__(self, index: int, previous_hash: str, data: str):
        self.index = index
        self.timestamp = int(time.time())
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.compute_hash()

    def compute_hash(self) -> str:
        block_string = f"{self.index}|{self.timestamp}|{self.data}|{self.previous_hash}"
        return hashlib.sha256(block_string.encode()).hexdigest()

class NodeBlockchain:
    def __init__(self, node_name: str):
        self.chain: List[Block] = []
        self.node_name = node_name
        self.create_genesis_block()

    def create_genesis_block(self):
        genesis = Block(0, "0", "Genesis Block")
        self.chain.append(genesis)

    def last_block(self) -> Block:
        return self.chain[-1]

    def add_block(self, data: str) -> Block:
        prev = self.last_block()
        new_block = Block(prev.index + 1, prev.hash, data)
        self.chain.append(new_block)
        return new_block

    def validate_chain(self) -> bool:
        """Check the integrity of the blockchain"""
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            prev = self.chain[i-1]
            if current.previous_hash != prev.hash:
                return False
            if current.hash != current.compute_hash():
                return False
        return True

    def display_chain(self):
        for blk in self.chain:
            print({
                "Index": blk.index,
                "Data": blk.data,
                "Hash": blk.hash,
                "Previous": blk.previous_hash,
                "Timestamp": blk.timestamp,
                "Node": self.node_name
            })

if __name__ == "__main__":
    # Node 1
    node1 = NodeBlockchain("Node 1")
    node1.add_block("Node1 Transaction 1")
    node1.add_block("Node1 Transaction 2")

    # Node 2
    node2 = NodeBlockchain("Node 2")
    node2.add_block("Node2 Transaction 1")

    # Display chains
    print("📜 Node 1 Chain:")
    node1.display_chain()

    print("\n📜 Node 2 Chain:")
    node2.display_chain()

    # Validate chains
    print("\n✅ Node 1 chain valid?", node1.validate_chain())
    print("✅ Node 2 chain valid?", node2.validate_chain())
