import sys
from math import gcd
from random import Random

# Deterministic Miller-Rabin bases for n < 3,317,044,064,679,887,385,961,981
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)  # deterministic for n < 2^64
SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
rng = Random(1234567)


def is_prime(n):
    if n < 2:
        return False
    for p in SMALL:
        if n % p == 0:
            return n == p
    d = n - 1
    r = (d & -d).bit_length() - 1
    d >>= r
    for a in BASES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    while True:
        y = rng.randrange(1, n)
        c = rng.randrange(1, n)
        m = 512
        g = r = q = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g


def factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out[n] = out.get(n, 0) + 1
        return
    d = pollard(n)
    factor(d, out)
    factor(n // d, out)


def sigma(n):
    fac = {}
    for p in SMALL:
        if p * p > n:
            break
        while n % p == 0:
            fac[p] = fac.get(p, 0) + 1
            n //= p
    if n > 1:
        factor(n, fac)
    result = 1
    for p, e in fac.items():
        result *= (pow(p, e + 1) - 1) // (p - 1)
    return result


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    nums = list(map(int, data[1:1 + int(data[0])]))
    cache = {}
    out = []
    for n in nums:
        if n not in cache:
            cache[n] = sigma(n)
        out.append(str(cache[n]))
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
