"""
SEAL 后端实现（适配最新 SEAL-Python API，已修复 scale 累积问题）
"""
import numpy as np
from typing import List, Tuple, Dict, Any
from heanalytics.core.base import IHomomorphicEncryption
from heanalytics.core.ciphertext import Ciphertext

class SEALBackend(IHomomorphicEncryption):
    def __init__(self, scheme: str, parameters: Dict[str, Any]):
        try:
            import seal
        except ImportError:
            raise ImportError(
                "请先从源码安装 SEAL-Python:\n"
                "git clone https://github.com/Huelse/SEAL-Python.git\n"
                "按文档编译安装"
            )
        self.seal = seal
        self.scheme = scheme.upper()
        self.params = parameters
        self._setup_context()

    def _setup_context(self):
        if self.scheme == 'CKKS':
            parms = self.seal.EncryptionParameters(self.seal.scheme_type.ckks)
        elif self.scheme == 'BFV':
            parms = self.seal.EncryptionParameters(self.seal.scheme_type.bfv)
        else:
            raise ValueError(f"不支持的方案: {self.scheme}")
        degree = self.params.get('poly_modulus_degree', 8192)
        parms.set_poly_modulus_degree(degree)
        parms.set_coeff_modulus(
            self.seal.CoeffModulus.Create(
                degree,
                self.params.get('coeff_modulus', [60, 40, 40, 60])
            )
        )
        self.context = self.seal.SEALContext(parms)
        self.scale = self.params.get('scale', 2**40)

    def generate_keys(self) -> Tuple[Any, Any, Any]:
        keygen = self.seal.KeyGenerator(self.context)
        sk = keygen.secret_key()
        pk = keygen.create_public_key()
        rk = keygen.create_relin_keys()
        self.encryptor = self.seal.Encryptor(self.context, pk)
        self.decryptor = self.seal.Decryptor(self.context, sk)
        self.evaluator = self.seal.Evaluator(self.context)
        self.encoder = self.seal.CKKSEncoder(self.context)
        self.relin_keys = rk
        return pk, sk, rk

    def encrypt(self, plaintext: List[float]) -> Ciphertext:
        arr = np.array(plaintext, dtype=np.float64)
        plain = self.encoder.encode(arr, self.scale)
        cipher = self.encryptor.encrypt(plain)
        return Ciphertext(cipher, 'SEAL')

    def decrypt(self, ciphertext: Ciphertext) -> List[float]:
        plain = self.seal.Plaintext()
        self.decryptor.decrypt(ciphertext.data, plain)
        arr = self.encoder.decode(plain)
        return arr.tolist()

    def add(self, ct1: Ciphertext, ct2: Ciphertext) -> Ciphertext:
        result = self.evaluator.add(ct1.data, ct2.data)
        return Ciphertext(result, 'SEAL')

    def multiply(self, ct1: Ciphertext, ct2: Ciphertext) -> Ciphertext:
        result = self.evaluator.multiply(ct1.data, ct2.data)
        result = self.evaluator.relinearize(result, self.relin_keys)
        result = self.evaluator.rescale_to_next(result)
        return Ciphertext(result, 'SEAL')

    def scalar_multiply(self, ct: Ciphertext, scalar: float) -> Ciphertext:
        # 1. 编码常量，使用密文当前的 scale
        plain = self.encoder.encode(float(scalar), ct.data.scale())
        # 2. 将明文切换到密文的参数层级
        self.evaluator.mod_switch_to_inplace(plain, ct.data.parms_id())
        # 3. 执行明文乘法
        result = self.evaluator.multiply_plain(ct.data, plain)
        # 4. 关键修复：rescale 防止 scale 累积过大
        result = self.evaluator.rescale_to_next(result)
        return Ciphertext(result, 'SEAL')
