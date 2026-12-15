#!/usr/bin/env python3
"""Sum of all positive divisors sigma(X) for up to 128 integers X < 2^62.

Method: strip small prime factors with one gcd against a primorial,
deterministic Miller-Rabin for 64-bit integers (the known 7-base set),
and Pollard's rho in Brent's form with batched gcd for what is left.
sigma is multiplicative, so it is assembled from the factorisation.
Reads /input/<id>.in (MAKEFUN_INPUT_DIR outside the grader) and writes
/output/<id>.out, one exact integer per line.
"""

import os
from math import gcd

# Deterministic Miller-Rabin bases for every n < 2^64.
MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def _primes_upto(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * len(sieve[i * i :: i])
    return [i for i, ok in enumerate(sieve) if ok]


SMALL_PRIMES = _primes_upto(1000)
PRIMORIAL = 1
for _p in SMALL_PRIMES:
    PRIMORIAL *= _p


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    r = (d & -d).bit_length() - 1
    d >>= r
    for a in MR_BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _brent(n):
    """One nontrivial factor of composite n (Pollard rho, Brent cycle)."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        # Seed varies with c so a retry never retraces the same walk; the
        # batch of 256 differences per gcd keeps gcd calls rare on the
        # hardest semiprimes (two ~2^31 factors) without overshooting far.
        y, r, q, g = 2 + c, 1, 1, 1
        m = 256
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1  # this polynomial cycled without splitting; try the next


def _factor_into(n, out):
    if n == 1:
        return
    if is_prime(n):
        out[n] = out.get(n, 0) + 1
        return
    d = _brent(n)
    _factor_into(d, out)
    _factor_into(n // d, out)


def sigma(x):
    factors = {}
    n = x
    g = gcd(n, PRIMORIAL)
    if g > 1:
        for p in SMALL_PRIMES:
            if g % p == 0:
                e = 0
                while n % p == 0:
                    n //= p
                    e += 1
                factors[p] = e
                if n == 1:
                    break
    if n > 1:
        _factor_into(n, factors)
    total = 1
    for p, e in factors.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    cache = {}
    lines = []
    for x in nums[1 : 1 + nums[0]]:
        v = cache.get(x)
        if v is None:
            v = cache[x] = sigma(x)
        lines.append(str(v))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
