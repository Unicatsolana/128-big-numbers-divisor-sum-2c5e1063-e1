import os
from math import gcd, isqrt

SMALL = [2]
for candidate in range(3, 1000, 2):
    if all(candidate % p for p in SMALL if p * p <= candidate):
        SMALL.append(candidate)

BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)  # exact below 2**64


def is_prime(n):
    if n % 2 == 0:
        return n == 2
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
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
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def sigma(n):
    result = 1
    m = n
    for p in SMALL:
        if p * p > m:
            break
        if m % p == 0:
            term = 1
            power = 1
            while m % p == 0:
                m //= p
                power *= p
                term += power
            result *= term
    if m == 1:
        return result
    if is_prime(m):
        return result * (m + 1)
    factors = {}
    stack = [m]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            factors[m] = factors.get(m, 0) + 1
            continue
        root = isqrt(m)
        if root * root == m:
            stack.append(root)
            stack.append(root)
            continue
        d = rho(m)
        stack.append(d)
        stack.append(m // d)
    for p, e in factors.items():
        result *= (p ** (e + 1) - 1) // (p - 1)
    return result


def main():
    input_dir = os.getenv("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(input_dir)[0]
    with open(os.path.join(input_dir, name), "rb") as f:
        numbers = map(int, f.read().split()[1:])
    cache = {}
    lines = []
    for n in numbers:
        if n not in cache:
            cache[n] = sigma(n)
        lines.append(str(cache[n]))
    with open(os.path.join(output_dir, name.replace(".in", ".out")), "w") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
