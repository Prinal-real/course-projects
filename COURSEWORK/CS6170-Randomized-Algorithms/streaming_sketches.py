import numpy as np, mmh3, random

def flajolet_martin(stream, m=32, seed=1234):
    R = [0]*m
    for x in stream:
        h = mmh3.hash(str(x), seed) & 0xffffffff
        j = h & (m-1)            # register index
        w = h >> int(np.log2(m))
        tz = (w & -w).bit_length() - 1
        R[j] = max(R[j], tz)
    phi = 0.77351
    Z = np.mean([2**r for r in R])
    return int(phi * m * m / Z)

def count_min(stream, d=5, w=1024):
    salts = [random.randint(1, 1<<31) for _ in range(d)]
    table = np.zeros((d,w), dtype=int)
    for x in stream:
        for i,s in enumerate(salts):
            j = mmh3.hash(str(x), s) % w
            table[i,j] += 1
    def query(x):
        return min(table[i, mmh3.hash(str(x), salts[i]) % w] for i in range(d))
    return query

if __name__ == "__main__":
    stream = [random.randint(1,5000) for _ in range(20000)]
    est = flajolet_martin(stream)
    q = count_min(stream)
    print("FM distinct estimate:", est)
    print("Count-Min example for key=42:", q(42))
