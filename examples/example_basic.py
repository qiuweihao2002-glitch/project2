#!/usr/bin/env python3
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import heanalytics as hea

def main():
    print("HEAnalytics 基础示例")
    factory = hea.HomomorphicEncryptionFactory()
    print("可用后端:", factory.list_backends())

    he = factory.create('SEAL', 'CKKS', {
        'poly_modulus_degree': 8192,
        'coeff_modulus': [60,40,40,60],
        'scale': 2**40
    })
    he.generate_keys()
    data = [1.5,2.3,3.7,4.2,5.1]
    enc = [he.encrypt([x]) for x in data]
    analytics = hea.CiphertextAnalytics(he)
    result = he.decrypt(analytics.encrypted_mean(enc))[0]
    print(f"密文平均值: {result:.4f}")

if __name__ == "__main__":
    main()
