"""
抽象基类定义
"""
from abc import ABC, abstractmethod
from typing import List, Tuple, Dict, Any

class IHomomorphicEncryption(ABC):
    """
    同态加密统一接口
    """

    @abstractmethod
    def generate_keys(self) -> Tuple[Any, Any, Any]:
        """生成密钥对"""
        pass

    @abstractmethod
    def encrypt(self, plaintext: List[float]):
        """加密明文数据"""
        pass

    @abstractmethod
    def decrypt(self, ciphertext) -> List[float]:
        """解密密文数据"""
        pass

    @abstractmethod
    def add(self, ct1, ct2):
        """密文加法"""
        pass

    @abstractmethod
    def multiply(self, ct1, ct2):
        """密文乘法"""
        pass

    @abstractmethod
    def scalar_multiply(self, ct, scalar: float):
        """密文标量乘法"""
        pass
