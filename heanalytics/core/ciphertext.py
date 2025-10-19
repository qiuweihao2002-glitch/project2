"""
密文数据结构
"""
from typing import Any

class Ciphertext:
    """统一的密文数据结构"""

    def __init__(self, backend_ciphertext: Any, backend_type: str):
        self._data = backend_ciphertext
        self._backend = backend_type

    @property
    def data(self) -> Any:
        return self._data

    @property
    def backend(self) -> str:
        return self._backend

    def __repr__(self) -> str:
        return f"Ciphertext(backend={self._backend})"
