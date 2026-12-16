"""A tiny elliptic curve for Session 2, Part 2.

The curve has the same equation as secp256k1,

    y^2 = x^3 + 7   (mod p)

but p is small, so a computer can search through every possible private key.

Run with:
    python toycurve.py 20
to make a toy key pair whose prime p has about 20 bits.
"""

import random
import sys

B = 7  # the "7" in y^2 = x^3 + 7

# The point at infinity is the "zero" of the curve: P + INFINITY == P.
INFINITY = None


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def add(P, Q, p):
    """Add two points on the curve y^2 = x^3 + 7 (mod p)."""
    if P is INFINITY:
        return Q
    if Q is INFINITY:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return INFINITY  # P + (-P) = 0
    if P == Q:
        slope = (3 * x1 * x1) * pow(2 * y1, -1, p) % p  # tangent line
    else:
        slope = (y2 - y1) * pow(x2 - x1, -1, p) % p  # line through P and Q
    x3 = (slope * slope - x1 - x2) % p
    y3 = (slope * (x1 - x3) - y1) % p
    return (x3, y3)


def multiply(k, P, p):
    """Compute k * P = P + P + ... + P (k times) using double-and-add.

    This takes about log2(k) steps, not k steps. That is why making a
    public key is fast, even on a real 256-bit curve.
    """
    result = INFINITY
    addend = P
    while k > 0:
        if k & 1:
            result = add(result, addend, p)
        addend = add(addend, addend, p)
        k >>= 1
    return result


def is_on_curve(P, p):
    if P is INFINITY:
        return True
    x, y = P
    return (y * y - (x * x * x + B)) % p == 0


def point_order(G, p):
    """Return n, the number of steps before G, 2G, 3G, ... gets back to zero.

    Hasse's theorem says the curve has between p + 1 - 2*sqrt(p) and
    p + 1 + 2*sqrt(p) points, so we only need to search that small window.
    """
    width = 2 * (int(p**0.5) + 1)
    n = p + 1 - width
    R = multiply(n, G, p)
    while R is not INFINITY:
        R = add(R, G, p)
        n += 1
    return n


def make_toy_curve(bits, rng=random):
    """Pick a prime p of about `bits` bits and a generator point G on y^2 = x^3 + 7.

    Returns (p, G, n) where n is the order of G: n * G is the point at infinity.
    We keep trying until n is prime, like on secp256k1, so there are no shortcuts.
    """
    while True:
        p = rng.randrange(2 ** (bits - 1), 2**bits)
        # p = 7 (mod 12) makes square roots easy and keeps the curve similar to secp256k1.
        if p % 12 != 7 or not is_prime(p):
            continue
        x = rng.randrange(1, p)
        rhs = (x**3 + B) % p
        y = pow(rhs, (p + 1) // 4, p)  # square root, works because p = 3 (mod 4)
        if (y * y) % p != rhs or y == 0:
            continue
        G = (x, y)
        n = point_order(G, p)
        if is_prime(n):
            return p, G, n


def make_toy_keypair(bits, rng=random):
    """Return (p, G, n, private_key, public_key) on a toy curve."""
    p, G, n = make_toy_curve(bits, rng)
    private_key = rng.randrange(1, n)
    public_key = multiply(private_key, G, p)
    return p, G, n, private_key, public_key


def main():
    bits = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    p, G, n, private_key, public_key = make_toy_keypair(bits)
    print("curve:       y^2 = x^3 + 7 (mod p)")
    print(f"p:           {p}  ({p.bit_length()} bits)")
    print(f"G:           {G}")
    print(f"n:           {n}  (the order of G: there are n possible private keys)")
    print(f"public key:  {public_key}")
    print(f"private key: {private_key}  (pretend you can't see this!)")

    # TODO (Part B): write find_private_key(p, G, public_key) that tries
    #                k = 1, 2, 3, ... until k * G == public_key.
    #                Hint: don't call multiply() each time. Keep a running
    #                total and add G once per step.


if __name__ == "__main__":
    main()
