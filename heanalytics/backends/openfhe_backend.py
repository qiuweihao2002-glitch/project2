"""
OpenFHE 后端占位
"""
from heanalytics.core.base import IHomomorphicEncryption

class OpenFHEBackend(IHomomorphicEncryption):
    def __init__(self, scheme, parameters):
        raise NotImplementedError("OpenFHE 后端待实现")

    def generate_keys(self): pass
    def encrypt(self, plaintext): pass
    def decrypt(self, ciphertext): pass
    def add(self, ct1, ct2): pass
    def multiply(self, ct1, ct2): pass
    def scalar_multiply(self, ct, scalar): pass
