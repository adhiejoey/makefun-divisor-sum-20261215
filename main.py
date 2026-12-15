#!/usr/bin/env python3
"""Sigma Sprint — sum of divisors for 128 big integers, fast.

Strategy, cheapest first:
  1. Sweep out small prime factors (primes up to 1000).
  2. Miller-Rabin (deterministic below 2^64) to spot prime remainders.
  3. Pollard-Brent rho to split stubborn composites.
  4. Sigma is multiplicative: for n = prod p^e, sigma(n) is the product
     of (p^(e+1) - 1) / (p - 1) over each prime power.
Duplicate inputs are answered from a cache.

Input:  first integer is the count, followed by that many values.
        With MAKEFUN_INPUT_DIR set, every *.in file there is answered
        into MAKEFUN_OUTPUT_DIR as the matching *.out file.
        Otherwise stdin is read and answers go to stdout, one per line.
Python standard library only.
"""

import os
import sys
from math import gcd
from pathlib import Path
from random import Random


def small_primes(limit=1000):
    """Sieve of Eratosthenes, returning every prime up to `limit`."""
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            step = i
            start = i * i
            sieve[start:limit + 1:step] = b"\x00" * ((limit - start) // step + 1)
    return [i for i in range(limit + 1) if sieve[i]]


SMALL = small_primes()

# This seven-base set is deterministic for every n below 2^64, and
# seven modular exponentiations beat twelve when 128 numbers queue up.
MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
SMALL_CHECK = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(n):
    if n < 2:
        return False
    for p in SMALL_CHECK:
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in MR_BASES:
        if a % n == 0:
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


_rng = Random(0x5163A)


def pollard_brent(n):
    """Return a nontrivial factor of composite n (Brent's rho variant)."""
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    while True:
        y = _rng.randrange(1, n)
        c = _rng.randrange(1, n)
        m = 128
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
        # unlucky polynomial; retry with fresh constants


def factor_into(n, bag):
    """Add the prime factorization of n into dict `bag` (prime -> exp)."""
    if n == 1:
        return
    if is_prime(n):
        bag[n] = bag.get(n, 0) + 1
        return
    # Perfect powers (p^2, p^3, ...) are rho's slowest case; peel them
    # off with exact integer roots before reaching for Pollard-Brent.
    for exp in (2, 3, 4, 5, 6, 7):
        root = round(n ** (1.0 / exp))
        for cand in (root - 2, root - 1, root, root + 1, root + 2):
            if cand > 1 and pow(cand, exp) == n:
                sub = {}
                factor_into(cand, sub)
                for p, e in sub.items():
                    bag[p] = bag.get(p, 0) + e * exp
                return
    d = pollard_brent(n)
    factor_into(d, bag)
    factor_into(n // d, bag)


def sigma(n, cache):
    if n in cache:
        return cache[n]
    if n <= 1:
        result = n if n == 1 else 0
        cache[n] = result
        return result
    rest = n
    bag = {}
    for p in SMALL:
        if p * p > rest:
            break
        if rest % p == 0:
            exp = 0
            while rest % p == 0:
                rest //= p
                exp += 1
            bag[p] = exp
        if rest == 1:
            break
    if rest > 1:
        factor_into(rest, bag)
    result = 1
    for p, exp in bag.items():
        # Geometric series 1 + p + ... + p^exp, built iteratively so
        # the intermediate numbers stay as small as the answer allows.
        series = 1
        term = 1
        for _ in range(exp):
            term *= p
            series += term
        result *= series
    cache[n] = result
    return result


def solve_text(text, cache):
    numbers = [int(tok) for tok in text.split()]
    if not numbers:
        return ""
    count, values = numbers[0], numbers[1:]
    values = values[:count] if count >= 0 else values
    return "\n".join(str(sigma(v, cache)) for v in values) + ("\n" if values else "")


def main():
    cache = {}
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR")
    if in_dir:
        out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
        out_dir.mkdir(parents=True, exist_ok=True)
        for in_path in sorted(Path(in_dir).glob("*.in")):
            answer = solve_text(in_path.read_text(), cache)
            (out_dir / (in_path.stem + ".out")).write_text(answer)
    else:
        sys.stdout.write(solve_text(sys.stdin.read(), cache))


if __name__ == "__main__":
    main()
