"""
密文统计分析
"""
from typing import List
from heanalytics.core.ciphertext import Ciphertext

class CiphertextAnalytics:
    def __init__(self, he_engine):
        self.engine = he_engine

    def encrypted_sum(self, ciphertexts: List[Ciphertext]) -> Ciphertext:
        if not ciphertexts:
            raise ValueError("密文列表不能为空")
        res = ciphertexts[0]
        for ct in ciphertexts[1:]:
            res = self.engine.add(res, ct)
        return res

    def encrypted_mean(self, ciphertexts: List[Ciphertext]) -> Ciphertext:
        s = self.encrypted_sum(ciphertexts)
        return self.engine.scalar_multiply(s, 1.0/len(ciphertexts))

    def encrypted_variance(self, ciphertexts: List[Ciphertext]) -> Ciphertext:
        mean_ct = self.encrypted_mean(ciphertexts)
        sqs = [self.engine.multiply(ct, ct) for ct in ciphertexts]
        mean_sq = self.encrypted_mean(sqs)
        mean_sq_ct = self.engine.multiply(mean_ct, mean_ct)
        return self.engine.add(mean_sq, self.engine.scalar_multiply(mean_sq_ct, -1.0))

    def encrypted_weighted_sum(self, ciphertexts: List[Ciphertext], weights: List[float]) -> Ciphertext:
        if len(ciphertexts) != len(weights):
            raise ValueError("密文和权重数量不匹配")
        weighted = [self.engine.scalar_multiply(ct, w) for ct, w in zip(ciphertexts, weights)]
        return self.encrypted_sum(weighted)
