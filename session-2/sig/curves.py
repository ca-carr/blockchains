"""Starter file for Session 2, Part 2: comparing curves.
Signs the same message with three different curves and prints the sizes.
Run with:
    python curves.py
"""

import hashlib

from ecdsa import NIST256p, SECP256k1, Ed25519, SigningKey

MESSAGE = b"ATU|group-00|hello"

# name, curve, hash function (Ed25519 always uses SHA-512 internally, so it takes none)
CURVES = [
    ("secp256k1 (ECDSA)", SECP256k1, hashlib.sha256),
    ("P-256     (ECDSA)", NIST256p, hashlib.sha256),
    ("Ed25519   (EdDSA)", Ed25519, None),
]


def main():
    for name, curve, hashfunc in CURVES:
        if hashfunc is None:
            private_key = SigningKey.generate(curve=curve)
        else:
            private_key = SigningKey.generate(curve=curve, hashfunc=hashfunc)
        public_key = private_key.get_verifying_key()

        if curve is Ed25519:
            signature = private_key.sign(MESSAGE)  # EdDSA is always deterministic
            public_bytes = public_key.to_string()  # Ed25519 keys are already 32 bytes
        else:
            signature = private_key.sign_deterministic(MESSAGE)
            public_bytes = public_key.to_string("compressed")

        ok = public_key.verify(signature, MESSAGE)

        print(name)
        print(f"  private key: {len(private_key.to_string())} bytes")
        print(f"  public key:  {len(public_bytes)} bytes  {public_bytes.hex()}")
        print(f"  signature:   {len(signature)} bytes")
        print(f"  verifies:    {ok}")
        print()

    # TODO (Part A): time 1000 signs and 1000 verifies for each curve.
    # TODO (Part A): check what happens if you verify a secp256k1 signature
    #                with a P-256 public key.


if __name__ == "__main__":
    main()
