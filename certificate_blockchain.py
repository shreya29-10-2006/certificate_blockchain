import hashlib
import json
from time import time

class CertificateBlockchain:
    def __init__(self):
        self.chain = []
        self.pending_certificates = []
        # Create the genesis block
        self.new_block(previous_hash="1", proof=100)

    def new_block(self, proof, previous_hash=None):
        """Create a new Block in the Blockchain"""
        block = {
            'index': len(self.chain) + 1,
            'timestamp': time(),
            'certificates': self.pending_certificates,
            'proof': proof,
            'previous_hash': previous_hash or self.hash(self.chain[-1])
        }

        self.pending_certificates = []
        self.chain.append(block)
        return block

    def add_certificate(self, student_name, certificate_id, course):
        """Add a new certificate to pending list"""
        certificate = {
            'student_name': student_name,
            'certificate_id': certificate_id,
            'course': course
        }
        self.pending_certificates.append(certificate)
        return self.last_block['index'] + 1

    @property
    def last_block(self):
        return self.chain[-1]

    @staticmethod
    def hash(block):
        """Hash a Block"""
        block_string = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()

    def proof_of_work(self, last_proof):
        """Simple Proof of Work Algorithm"""
        proof = 0
        while not self.valid_proof(last_proof, proof):
            proof += 1
        return proof

    @staticmethod
    def valid_proof(last_proof, proof):
        guess = f'{last_proof}{proof}'.encode()
        guess_hash = hashlib.sha256(guess).hexdigest()
        return guess_hash[:4] == "0000"


# ----------------- DEMO -----------------
if __name__ == '__main__':
    blockchain = CertificateBlockchain()

    print("Certificate Blockchain Started ✅")

    # Add certificates
    blockchain.add_certificate("Alice", "CERT001", "Python Basics")
    blockchain.add_certificate("Bob", "CERT002", "Data Science")
    blockchain.add_certificate("Charlie", "CERT003", "Blockchain Fundamentals")

    # Mine a block (confirm certificates)
    last_proof = blockchain.last_block['proof']
    proof = blockchain.proof_of_work(last_proof)
    previous_hash = blockchain.hash(blockchain.last_block)
    block = blockchain.new_block(proof, previous_hash)

    print("New Block Mined:", block)
    print("Full Blockchain:", blockchain.chain)
