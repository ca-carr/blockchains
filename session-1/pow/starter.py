"""Starter file for the Session 1 proof-of-work exercise.

Run it with:
    python starter.py

It shows how to compute a SHA-256 digest in Python, then finishes.
Your job is to build the verifier and solver yourselves (see part3-proof-of-work.md).
"""

import hashlib


def main():
    message = "hello blockchain"

    # SHA-256 works on bytes, so encode the string as UTF-8 first.
    digest = hashlib.sha256(message.encode("utf-8")).hexdigest()

    print(f"message: {message}")
    print(f"sha256:  {digest}")


if __name__ == "__main__":
    main()
