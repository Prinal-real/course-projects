import argparse, random

def is_probable_prime(n, k=10):
    if n < 2: return False
    small = [2,3,5,7,11,13,17,19,23,29]
    if n in small: return True
    if any(n % p == 0 for p in small): return False
    d = n-1; r=0
    while d % 2 == 0:
        d//=2; r+=1
    for _ in range(k):
        a = random.randrange(2, n-2)
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(r-1):
            x = pow(x, 2, n)
            if x == n-1: break
        else:
            return False
    return True

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument('--n', type=int, required=True)
    ap.add_argument('--iters', type=int, default=10)
    args = ap.parse_args()
    print(is_probable_prime(args.n, args.iters))
