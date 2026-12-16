# Part 1: Signing and Verifying Messages

A hash tells you whether data has changed. It does not tell you **who** created the data. Anyone can compute a hash. To prove authorship, blockchains use **digital signatures**.

Each user has a **key pair**:
- A **private key**, which only the owner knows. It is used to **sign**.
- A **public key**, which is shared with everyone. It is used to **verify**.

Anyone with the public key can check that a signature was made by the matching private key. Nobody can make a valid signature without the private key.

In this part your group will generate keys, sign text messages, verify them and swap signed messages with other groups. We use **ECDSA** on the **secp256k1** curve, the same scheme used by Bitcoin and Ethereum. In Part 2 you will compare it with other curves.

## Learning outcomes

By the end of this part, you should be able to:
- Explain the roles of the private key, the public key and the signature
- Sign and verify messages in Python
- Explain why a signature only covers the exact bytes that were signed
- Explain what a signature proves, and what it does not prove

> ⚠️ **Never commit a private key.** The keys in this session are for practice only, but treat them as you would a real one. In a real blockchain, anyone who sees your private key can spend your money.

---

## Part A: Set up and run the starter

1. In your team repository, create a `sig/` directory. Copy into it the files [`starter.py`](./sig/starter.py), [`requirements.txt`](./sig/requirements.txt) and [`.gitignore`](./sig/.gitignore) from the course repository's `session-2/sig/` directory.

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

4. Run it two or three more times and compare the output.

Questions:
- Which values change each time you run the starter? Why?
- How long, in bytes, are the private key, the public key and the signature?
- Read the `.gitignore`. Why does it list `*.key` and `private*`?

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
- Given a public key, can you work out the private key? Why or why not?
- Given a private key, can you work out the public key? Try it.
- In proof of work, the solver did lots of work and the verifier did very little. Is there a similar imbalance here? Between which two things?

---

## Part C: Sign and verify text strings

Create two scripts:

**`sign.py`** takes a message, loads your private key and prints:
- The message
- Your public key
- The signature, as hex

**`verify.py`** takes a public key, a message and a signature (all as hex or text) and reports whether the signature is **valid** or **invalid**. It must not need any private key.

Use `sign_deterministic` to sign. When verifying, a bad signature raises `BadSignatureError`, so catch it and report "invalid" rather than crashing.

Test your verifier with these vectors. They were all created with the lecturer's demo key, whose public key is:

```
0270c23382aa04ac7d3bf7aced1a42cde1609026e64fa2a015229cc01e1f507fc4
```

The valid signature for the message `ATU|group-00|hello` is:

```
7928558abd880b407a8dbbaa904ea512ad411dd5c42e0d536a5cc4b333bcd57bd8bae618c5db2a733300e5f817d9bfd2aff09cbb8d8bf11c2c5d901053eff13f
```

| # | Public key | Message | Signature | Valid? |
|---|------------|---------|-----------|--------|
| 1 | lecturer's | `ATU\|group-00\|hello` | the valid signature above | ✅ yes |
| 2 | lecturer's | `ATU\|group-00\|hello` | the valid signature with its **last** character changed from `f` to `0` | ❌ no |
| 3 | lecturer's | `ATU\|group-00\|Hello` | the valid signature above | ❌ no |
| 4 | `02c5ee688f0251fdc5cfd9cb7a95da9639bec3c1485201fcd9a7450731de9f653b` | `ATU\|group-00\|hello` | the valid signature above | ❌ no |

Questions:
- Vectors 2, 3 and 4 fail for three different reasons. What is each reason?
- In vector 3 only one letter changed. What property of the hash function, from Session 1, explains why the signature no longer matches?
- Sign the same message twice with `sign_deterministic`. Then sign it twice with `sign` instead. What is different? Why might you prefer one over the other? (Search for *RFC 6979* and the *PlayStation 3 ECDSA* failure.)

---

## Part D: Swap signed messages with other groups

1. Each group adds its public key to a shared list. Your lecturer will tell you where, for example a shared document or a file in a class repository. Label it with your group number.
2. Sign a message of the form `ATU|group-XX|<any text you like>` and send the message and signature to another group. Send them through a different channel from the public key list, for example chat or email.
3. Verify the messages you receive using the sender's public key from the shared list.
4. **Forge one.** Take a message and signature you received, change the text, and send it to a third group, claiming it came from the original sender. Does their verifier catch it?

Questions:
- Why should the public key come from a different place than the message and signature?
- Suppose an attacker edits the shared public key list and replaces your public key with their own. What could they then do? How do real systems try to prevent this?
- A message signed by group 3 says `ATU|group-03|pay group-05 10 coins`. Group 5 receives it and forwards the same message and signature to the lecturer a second time. Is the signature still valid? Why is this a problem if the message is a payment? (You will fix this in Part 3.)

---

## Part E: What a signature proves

Discuss these as a group and write your answers in `sig/ANSWERS.md`.

- A valid signature proves the signer **had** the private key. Does it prove **who** the signer is?
- A valid signature proves the message has not changed **since** it was signed. Does it prove **when** it was signed?
- If you lose your private key, what happens to anything that belongs to your public key?
- If someone steals your private key, can you "cancel" it? Compare this with what happens when you lose a bank card.
- Bitcoin addresses are not public keys. They are a hash of the public key. Compute the SHA-256 of your public key's bytes and take the first 40 hex characters as a simple *address*. What might be the benefits of sharing an address rather than a public key?

---

## Deliverables

In your team repository, merged into `main` through pull requests:
1. `sig/starter.py`, `sig/requirements.txt` and `sig/.gitignore` (Part A)
2. `sig/keygen.py`, with your group's **public** key committed, and your private key **not** committed (Part B)
3. `sig/sign.py` and `sig/verify.py`, with the results for all four test vectors (Part C)
4. A message signed by another group, and your verifier's output for it (Part D)
5. A `sig/ANSWERS.md` with your group's answers to the questions

## Next

Continue to [part2-choosing-a-curve.md](./part2-choosing-a-curve.md).
