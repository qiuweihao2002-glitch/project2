#!/usr/bin/env python3
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import heanalytics as hea

def benchmark(name):
    print(f"Testing {name}")
    factory = hea.HomomorphicEncryptionFactory()
    if name not in factory.list_backends():
        print(f"{name} unavailable")
        return
    he = factory.create(name, 'CKKS', {
        'poly_modulus_degree': 8192,
        'coeff_modulus': [60,40,40,60],
        'scale': 2**40
    })
    he.generate_keys()
    data = list(range(1,101))
    start = time.time()
    enc = [he.encrypt([x]) for x in data]
    analytics = hea.CiphertextAnalytics(he)
    _ = he.decrypt(analytics.encrypted_mean(enc))[0]
    print("Time:", time.time()-start, "s")

def main():
    benchmark('SEAL')
    benchmark('OpenFHE')

if __name__ == "__main__":
    main()
