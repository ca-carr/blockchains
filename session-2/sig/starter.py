"""Starter file for the Session 2 digital signatures exercise.
Run with:
    python starter.py
"""

import hashlib

from ecdsa import SECP256k1, BadSignatureError, SigningKey


def main():
    # 1. Generate a new random private key on the secp256k1 curve.
    private_key = SigningKey.generate(curve=SECP256k1, hashfunc=hashlib.sha256)

    # 2. Derive the matching public key. Anyone may see this.
    public_key = private_key.get_verifying_key()

    message = "hello blockchain"

    # 3. Sign the message. Like hashing, signing works on bytes.
    #    sign_deterministic always gives the same signature for the same key and message.
    signature = private_key.sign_deterministic(message.encode("utf-8"))

    print(f"message:     {message}")
    print(f"private key: {private_key.to_string().hex()}  (keep this secret!)")
    print(f"public key:  {public_key.to_string('compressed').hex()}")
    print(f"signature:   {signature.hex()}")

    # 4. Verify the signature using only the public key, the message and the signature.
    try:
        public_key.verify(signature, message.encode("utf-8"))
        print("verify:      valid")
    except BadSignatureError:
        print("verify:      INVALID")


if __name__ == "__main__":
    main()
