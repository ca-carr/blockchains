# Part 2: Choosing a Curve

In Part 1 you signed messages with ECDSA on the **secp256k1** curve, the curve Bitcoin and Ethereum use. It is only one of many. Phones, web browsers, bank cards and other blockchains also sign with elliptic curves, and they often use **different** ones.

A curve is a set of public numbers that everyone agrees on: an equation, a prime `p`, a starting point `G` and the number of points `n`. The signer and the verifier must use the same curve. Choosing one means trading off security, speed, size, hardware support, standards and **trust** in whoever picked the numbers.

In this part your group will compare five curves:

| Curve | Also called | Type |
|-------|-------------|------|
| **secp256k1** | | Ordinary curve, used with ECDSA and Schnorr |
| **P-256** | secp256r1, prime256v1, NIST P-256 | Ordinary curve, used with ECDSA |
| **Ed25519** | Curve25519 (in a different form) | Ordinary curve, used with EdDSA |
| **BN254** | alt_bn128, bn128, BN256 | **Pairing-friendly** curve |
| **BLS12-381** | | **Pairing-friendly** curve |

Keep working in the `sig/` directory of your group repository.

## Learning outcomes

By the end of this part, you should be able to:
- Explain what the "256" in a curve's name has to do with its security level
- Compare curves by size, standards, hardware support and trust
- Justify a choice of curve for a given system

---

## Part A: The same message, three curves

1. Copy [`curves.py`](./sig/curves.py) into your `sig/` directory and run it:
    ```bash
    python curves.py
    ```
    It signs the same message with secp256k1, P-256 and Ed25519 and prints the size of each key and signature.

2. Complete the `TODO` in `curves.py`: try to verify a secp256k1 signature with a P-256 public key. What happens?

Questions:

1. The three curves give almost the same sizes. Why? What does "256" refer to?
2. Ed25519 has no `sign_deterministic`, because every Ed25519 signature is deterministic. Why is that a safety feature? (Search for the *PlayStation 3 ECDSA* failure.)

---

## Part B: How hard is it to find a private key?

A public key is `k × G`: the starting point `G` added to itself `k` times, where `k` is the private key. Going forwards is fast. Going backwards, from the public key to `k`, is called the **discrete logarithm problem**. The security of every curve in this part depends on it being hard.

To see *how* hard, attack curves that are deliberately tiny.

1. Copy [`toycurve.py`](./sig/toycurve.py) into your `sig/` directory and run it:
    ```bash
    python toycurve.py 16
    ```
    It makes a toy key pair on the curve `y² = x³ + 7 (mod p)`, the same equation as secp256k1, but with a 16-bit prime `p` instead of a 256-bit one.

2. Write `find_private_key(p, G, public_key)`. Try `k = 1, 2, 3, ...` until `k × G` equals the public key. Use the `add` function and keep a running total: don't call `multiply` each time.

3. Time your attack for 16, 20 and 24 bits. Split the sizes across your group.

The best known attack on a good curve, **Pollard's rho**, is faster than trying every `k`: it needs about `√n` steps instead of `n`. So a 256-bit curve gives about **128 bits of security**: an attacker needs about 2¹²⁸ steps.

Questions:

3. How does the time change as you add bits? Use your results to estimate how long your laptop would take to break a 256-bit key by trying every `k`.
4. Bitcoin miners together compute about 10²¹ SHA-256 hashes every second. Suppose each of those were a step of Pollard's rho instead. Roughly how long would 2¹²⁸ steps take? Compare it with the age of the universe (about 4 × 10¹⁷ seconds).

---

## Part C: Curve experts

Each person in your group takes **one** curve card below. Research the questions on your card using the internet and the standards documents, and write down your sources. Then explain your curve to the rest of your group in **2 minutes**. If your group has fewer than 5 people, leave out BLS12-381.

Together, fill in this table:

| Curve | Who chose it? | Used by | Why use it? | Why not use it? | Would we choose it for a new system? |
|-------|---------------|---------|-------------|-----------------|--------------------------------------|
| secp256k1 | | | | | |
| P-256 | | | | | |
| Ed25519 | | | | | |
| BN254 | | | | | |
| BLS12-381 | | | | | |

### Card 1: secp256k1

1. Who decided to use it for Bitcoin, and why was it an unusual choice at the time?
2. Is it approved by NIST for general use (see *NIST SP 800-186*)? Does your phone's secure hardware support it?
3. In 2021 Bitcoin added Schnorr signatures on the same curve (*BIP-340*, part of *Taproot*). What can they do that ECDSA can't?

### Card 2: P-256

1. Who published it, and how were its numbers chosen? Why are some people suspicious of them? (Search *SafeCurves* and *Dual_EC_DRBG*.)
2. Where is it used outside blockchains? Think of web browsers, **passkeys**, phones' secure hardware and bank cards.
3. Why did Ethereum add a cheap way to verify P-256 signatures in 2025 (*EIP-7951*)? What kind of wallet does this make possible?

### Card 3: Ed25519

1. Who designed it, and what were the design goals?
2. Why is it harder to implement wrongly than ECDSA?
3. Which blockchains use it? Could Bitcoin have used it in 2009?

### Card 4: BN254

1. BN254 is **pairing-friendly**. What can you do with a pairing that you can't do on an ordinary curve? (Two big answers: *BLS signatures* and *zk-SNARKs*.)
2. It was designed for 128 bits of security. Since 2016 it is estimated at about 100 bits (search *exTNFS*). Why is it still widely used on Ethereum?
3. Zcash used BN254 at launch and then moved away from it. Which curve did it move to, and why?

### Card 5: BLS12-381

1. Who designed it, and for which project?
2. Ethereum's validators sign with **BLS signatures** on this curve. What is **signature aggregation**, and why does it matter when there are hundreds of thousands of validators?
3. How large are its public keys and signatures, compared with secp256k1?

---

## Part D: Pick a curve

Choose **two** of these scenarios, including scenario 5. For each one, choose a curve (or more than one, or none) and give **two reasons**.

1. **Passkey wallet.** A wallet that lets users approve Ethereum payments with Face ID or a fingerprint, using the secure chip already in their phone.
2. **Bitcoin hardware wallet.** A small device that must work with existing Bitcoin and Ethereum wallets.
3. **A brand new blockchain.** You want fast verification, small signatures and an implementation that is hard to get wrong.
4. **A million validators.** Hundreds of thousands of validators must each sign the same block, and every node must check all of those signatures quickly.
5. **Your Session 1 chain.** If you added signed transactions to the chain you built in Session 1, which curve would your group use?

---

## Deliverables

Add to your **answers sheet**:
1. Your answers to every question in this part
2. Your timings for the toy curve attack
3. Your completed curve table, with sources
4. Your two scenarios, your choices and your reasons

Your code also goes in your group repository, merged into `main` through pull requests: `sig/curves.py` and `find_private_key`.

## Next

Continue to [part3-transactions.md](./part3-transactions.md).
