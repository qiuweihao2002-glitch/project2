#!/usr/bin/env python3
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import heanalytics as hea

def main():
    print("统计分析示例")
    factory = hea.HomomorphicEncryptionFactory()
    he = factory.create('SEAL', 'CKKS', {
        'poly_modulus_degree': 8192,
        'coeff_modulus': [60,40,40,60],
        'scale': 2**40
    })
    he.generate_keys()
    data = [5,10,15,20]
    enc = [he.encrypt([x]) for x in data]
    analytics = hea.CiphertextAnalytics(he)
    s = he.decrypt(analytics.encrypted_sum(enc))[0]
    m = he.decrypt(analytics.encrypted_mean(enc))[0]
    v = he.decrypt(analytics.encrypted_variance(enc))[0]
    print(f"Sum={s}, Mean={m}, Var={v}")

if __name__ == "__main__":
    main()
