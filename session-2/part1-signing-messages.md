# Part 1: Signing and Verifying Messages

A hash tells you whether data has changed. It does not tell you **who** created the data. Anyone can compute a hash. To prove authorship, blockchains use **digital signatures**.

Each user has a **key pair**:
- A **private key**, which only the owner knows. It is used to **sign**.
- A **public key**, which is shared with everyone. It is used to **verify**.

Anyone with the public key can check that a signature was made by the corresponding private key. Nobody should be able to make a valid signature without the private key.

In this part your group will generate keys, sign messages, verify them and swap signed messages with another group. We use **ECDSA** on the **secp256k1** curve, the same scheme used by Bitcoin and Ethereum. In Part 2 you will compare it with other curves.

## Learning outcomes

By the end of this part, you should be able to:
- Explain the roles of the private key, the public key and the signature
- Sign and verify messages in Python
- Explain why a signature only covers the exact bytes that were signed
- Explain what a signature proves, and what it does not prove

> ⚠️ **Never commit a private key.** The keys in this session are for practice only, but treat them as you would a real one. In a real blockchain, anyone who sees your private key can spend your money.

---

## Part A: Set up and run the starter

1. In your group repository, create a `sig/` directory. Copy into it the files [`starter.py`](./sig/starter.py), [`requirements.txt`](./sig/requirements.txt) and [`.gitignore`](./sig/.gitignore) from the course repository's `session-2/sig/` directory.

2. Create and activate a virtual environment, and install the requirements, as you did in Session 1:
    ```bash
    cd sig
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    ```

3. Run the starter:
    ```bash
    python starter.py
    ```
    It generates a new key pair, signs the message `hello blockchain`, and verifies the signature.

4. Run it two more times and compare the output.

Questions:

1. Which values change each time you run the starter? Why?
2. How long, in bytes, are the private key, the public key and the signature?
3. Read the `.gitignore`. Why does it list `*.key` and `private*`?

---

## Part B: Key generation

Create `keygen.py`. It should:
- Generate a new private key
- Save the private key as hex to a file, for example `private.key`
- Save the public key (compressed, as hex) to a file, for example `public.txt`
- Print the public key

Then add a way to **load** both keys back from their files. The `ecdsa` library provides `SigningKey.from_string(...)` and `VerifyingKey.from_string(...)`. Remember to pass `curve=SECP256k1` and `hashfunc=hashlib.sha256`.

Check that `git status` does **not** show your private key file before you commit.

Questions:

4. Given a public key, can you work out the private key? Why or why not?
5. Given a private key, can you work out the public key? Demonstrate it.
6. In proof of work, the solver does a lot of work and the verifier does very little. Is there a similar imbalance here, and if so, between which two tasks? Give evidence.

---

## Part C: Sign and verify text strings

Create two scripts:

**`sign.py`** takes a message, loads your private key and prints:
- The message
- Your public key
- The signature, as hex

**`verify.py`** takes a public key, a message and a signature (all as hex or text) and reports whether the signature is **valid** or **invalid**. It must not need any private key.

Test your verifier with the four vectors below. They use these two public keys and two signatures:

```
Key X:        0270c23382aa04ac7d3bf7aced1a42cde1609026e64fa2a015229cc01e1f507fc4
Key Y:        02c5ee688f0251fdc5cfd9cb7a95da9639bec3c1485201fcd9a7450731de9f653b

Signature S1: 7928558abd880b407a8dbbaa904ea512ad411dd5c42e0d536a5cc4b333bcd57bd8bae618c5db2a733300e5f817d9bfd2aff09cbb8d8bf11c2c5d901053eff13f
Signature S2: 7928558abd880b407a8dbbaa904ea512ad411dd5c42e0d536a5cc4b333bcd57bd8bae618c5db2a733300e5f817d9bfd2aff09cbb8d8bf11c2c5d901053eff130
```

Run `verify.py` on each vector and fill in the last column.

| Vector | Public key | Message | Signature | Valid? |
|--------|------------|---------|-----------|--------|
| A | Key Y | `ATU\|group-00\|hello` | S1 | |
| B | Key X | `ATU\|group-00\|Hello` | S1 | |
| C | Key X | `ATU\|group-00\|hello` | S1 | |
| D | Key X | `ATU\|group-00\|hello` | S2 | |

Questions:

7. Which vectors are valid? For each invalid one, what is different from a valid vector, and why does that make it fail?
8. Compare the messages and signatures closely. Some differ by a single character. Why is a small change enough to make verification fail? Which property of hash functions explains this?
9. Sign the same message twice with `sign_deterministic`. Then sign it twice with `sign` instead. What is different? Why might you prefer one over the other? (Search for *RFC 6979* and the *PlayStation 3 ECDSA* failure.)

---

## Part D: Swap signed messages with another group

Find another group to work with.

1. Swap public keys with the other group.
2. Sign a message of the form `ATU|group-XX|<any text you like>` and send the message and signature to the other group.
3. Verify the message you receive using the other group's public key.
4. **Forge one.** Change the text of a message you have signed, keep the old signature, and send it to the other group as if it were genuine. Does their verifier catch it?

Questions:

10. How do you know the public key you received really belongs to the other group? Why might it be safer to get the key through a different channel from the message and signature?
11. Suppose an attacker replaced the other group's public key with their own before it reached you. What could they then do? How do real systems try to prevent this?
12. A message signed by group 3 says `ATU|group-03|pay group-05 10 coins`. Group 5 receives it and later presents the same message and signature a second time. Is the signature still valid? Why is this a problem if the message is a payment?

---

## Part E: What a signature proves

Discuss these as a group.

13. A valid signature proves the signer **had** the private key. Does it prove **who** the signer is?
14. A valid signature proves the message has not changed **since** it was signed. Does it prove **when** it was signed?
15. If you lose your private key, what happens to anything that belongs to your public key?
16. If someone steals your private key, can you "cancel" it? Compare this with what happens when you lose a bank card.
17. Bitcoin addresses are not public keys. They are a hash of the public key. Compute the SHA-256 of your public key's bytes and take the first 40 hex characters as a simple *address*. What might be the benefits of sharing an address rather than a public key?

---

## Deliverables

Your **answers sheet**, sent to the module convenor, with your group number and:
1. Your answers to every question in this part
2. What your verifier says for each test vector
3. The message and signature you received from the other group, and your verifier's output for it

Your code also goes in your group repository, merged into `main` through pull requests: `sig/keygen.py`, `sig/sign.py` and `sig/verify.py`, with your **public** key committed and your private key **not** committed.

## Next

Continue to [part2-choosing-a-curve.md](./part2-choosing-a-curve.md).
