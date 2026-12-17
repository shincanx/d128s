from math import gcd, isqrt
import os, glob
P = [i for i in range(2, 1000) if all(i % j for j in range(2, isqrt(i) + 1))]
def prime(n):
    for p in P[:12]:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True
def rho(n):
    c = 1
    while True:
        y, r, q, g = 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(256, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n); k += 256
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g < n:
            return g
        c += 1
def fac(n, f):
    if n == 1:
        return
    r = isqrt(n)
    if r * r == n:
        fac(r, f); fac(r, f); return
    if prime(n):
        f.append(n); return
    d = rho(n); fac(d, f); fac(n // d, f)
def sigma(n):
    f = []
    for p in P:
        if p * p > n:
            break
        while n % p == 0:
            f.append(p); n //= p
    if n > 1:
        fac(n, f)
    s = 1
    for p in set(f):
        s *= (p ** (f.count(p) + 1) - 1) // (p - 1)
    return s
def main():
    i = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    o = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    for fn in glob.glob(i + '/*.in'):
        d = list(map(int, open(fn).read().split()))
        out = '\n'.join(str(sigma(x)) for x in d[1:d[0] + 1])
        open(os.path.join(o, os.path.basename(fn)[:-3] + '.out'), 'w').write(out + '\n')
main()
