# Part 2: Choosing a Curve

In Part 1 you signed messages with ECDSA on the **secp256k1** curve. That is the curve Bitcoin and Ethereum use, but it is only one of many. Your phone, your web browser, your bank card and other blockchains all sign things with elliptic curves, and they often use **different** ones.

A curve is a set of public numbers that everyone agrees on: an equation, a prime `p`, a starting point `G` and the number of points `n`. Both the signer and the verifier must use the same curve. Choosing a curve means trading off security, speed, size, hardware support, standards and **trust** in whoever picked the numbers.

In this part your group will compare five curves:

| Curve | Also called | Type |
|-------|-------------|------|
| **secp256k1** | | Ordinary curve, used with ECDSA and Schnorr |
| **P-256** | secp256r1, prime256v1, NIST P-256 | Ordinary curve, used with ECDSA |
| **Ed25519** | Curve25519 (in a different form) | Ordinary curve, used with EdDSA |
| **BN254** | alt_bn128, bn128, BN256 | **Pairing-friendly** curve |
| **BLS12-381** | | **Pairing-friendly** curve |

For each one you will ask: **why might we want to use it, and why might we not want to use it any more?**

Keep working in the `sig/` directory of your team repository.

## Learning outcomes

By the end of this part, you should be able to:
- Explain what the "256" in a curve's name has to do with its security level
- Compare curves by key size, signature size, speed, standards and hardware support
- Explain why the way a curve's parameters were chosen matters for trust
- Explain what a pairing-friendly curve adds, and what it costs
- Justify a choice of curve for a given system, and say when a curve is no longer a good choice

---

## Part A: The same message, three curves

1. Copy [`curves.py`](./sig/curves.py) into your `sig/` directory and add `py_ecc` to your `requirements.txt` (you will need it in Part E). Reinstall the requirements.

2. Run it:
    ```bash
    python curves.py
    ```
    It signs the same message with secp256k1, P-256 and Ed25519 and prints the size of each key and signature.

3. Complete the two `TODO`s in `curves.py`:
    - Time 1000 signs and 1000 verifies for each curve, using `time.perf_counter()`.
    - Try to verify a secp256k1 signature with a P-256 public key. What happens?

4. Record your results in a table in `sig/CURVES.md`:

    | Curve | Private key (bytes) | Public key (bytes) | Signature (bytes) | Sign (ms) | Verify (ms) |
    |-------|---------------------|--------------------|-------------------|-----------|-------------|
    | secp256k1 | | | | | |
    | P-256 | | | | | |
    | Ed25519 | | | | | |

Questions:
- The three curves give almost the same sizes. Why? What does "256" refer to?
- The `ecdsa` library is written in pure Python. Your timings may not match how fast these curves are in real wallets and browsers. What else, apart from the curve, affects how fast signing is in practice?
- Ed25519 has no `sign_deterministic`. Every Ed25519 signature is deterministic. Why is that a safety feature? (Think back to the *PlayStation 3* question in Part 1.)
- A Bitcoin wallet and an iPhone both hold a 32-byte private key. Could you use the same key on both curves? Why would that be a bad idea even if you could?

---

## Part B: How hard is it to find a private key?

A public key is `k × G`: the starting point `G` added to itself `k` times, where `k` is the private key. Going forwards is fast. Going backwards, from the public key to `k`, is called the **discrete logarithm problem**, and the security of every curve in this part depends on it being hard.

To see *how* hard, you will attack curves that are deliberately tiny.

1. Copy [`toycurve.py`](./sig/toycurve.py) into your `sig/` directory and run it:
    ```bash
    python toycurve.py 16
    ```
    It makes a toy key pair on the curve `y² = x³ + 7 (mod p)`, the same equation as secp256k1, but with a 16-bit prime `p` instead of a 256-bit one.

2. Write `find_private_key(p, G, public_key)`. Try `k = 1, 2, 3, ...` until `k × G` equals the public key. Use the `add` function and keep a running total: don't call `multiply` each time.

3. Split the work across your team. Each person times the attack for a different size: 16, 20, 22, 24 and 26 bits. Run each size at least twice, as you did for proof-of-work difficulty in Session 1. Add the results to `CURVES.md`.

4. Plot or tabulate time against bits. Use it to estimate how long your laptop would take for a 256-bit curve.

Brute force is not the best attack. The best known attack on a good curve, **Pollard's rho**, needs about `√n` steps instead of `n`. So a 256-bit curve gives about **128 bits of security**: an attacker needs about 2¹²⁸ steps.

Questions:
- Making a public key from a private key uses `multiply`, which takes about 256 steps on a 256-bit curve. Breaking it takes about 2¹²⁸ steps. Compare this with the solver and verifier in proof of work.
- Bitcoin miners together compute about 10²¹ SHA-256 hashes every second. Suppose every one of those were a step of Pollard's rho instead. Roughly how long would 2¹²⁸ steps take? Compare it with the age of the universe (about 4 × 10¹⁷ seconds).
- BN254 has 254 bits, so Pollard's rho needs about 2¹²⁷ steps. Yet many cryptographers now say it gives only about **100 bits** of security. How much easier is 2¹⁰⁰ than 2¹²⁸? Keep this question in mind for Part C.
- `toycurve.py` only accepts a generator `G` whose order `n` is prime. Why might a curve where `n` has small factors be weak? (Search for *Pohlig–Hellman*.)

---

## Part C: Curve experts (jigsaw)

Your team of 5 will split up. Each person becomes the expert on **one** curve, works with the experts on the same curve from other teams, and then comes back to teach their own team.

1. **Pick (5 min).** In your team, each person picks one curve card below. Every curve must be covered.
2. **Expert groups (20 min).** Find the people from other teams who have the same curve. Sit together and research the questions on your card. Use the internet, the standards documents and the links you find. Write down your sources.
3. **Teach back (15 min).** Return to your team. Each expert has **2 minutes** to explain their curve, then fills in their row of the comparison table below.
4. **Agree (5 min).** As a team, fill in the last column.

Add this table to `CURVES.md`:

| Curve | Who chose it, and how? | Used by | Why use it? | Why not use it (any more)? | Security today (bits) | Would we choose it for a new system? |
|-------|------------------------|---------|-------------|----------------------------|-----------------------|--------------------------------------|
| secp256k1 | | | | | | |
| P-256 | | | | | | |
| Ed25519 | | | | | | |
| BN254 | | | | | | |
| BLS12-381 | | | | | | |

### Card 1: secp256k1

- Who decided to use it for Bitcoin, and when? It was an unusual choice at the time. Why?
- How were its numbers chosen? Compare this with how P-256's numbers were chosen (ask your P-256 expert).
- Is secp256k1 approved by NIST for general use? (Look at *NIST SP 800-186*.) Does your phone's secure hardware support it?
- What is **signature malleability** in ECDSA? How did it affect Bitcoin (search *Mt. Gox malleability*), and how do Bitcoin and Ethereum prevent it now?
- In 2021 Bitcoin added a new signature scheme on the same curve (*BIP-340*, part of *Taproot*). What is it, and what can it do that ECDSA can't?

### Card 2: P-256

- Who published it, and how were its numbers chosen? What is the "seed", and why are some people suspicious of it? (Search *SafeCurves* and *Dual_EC_DRBG*.)
- Has anyone found a weakness in P-256 itself?
- Where is it used outside blockchains? Think of web browsers (TLS), **passkeys** (WebAuthn), phones' secure hardware, bank cards and ID cards.
- Why did Ethereum add a special, cheap way to verify P-256 signatures in 2025 (*EIP-7951*, based on *RIP-7212*)? What kind of wallet does this make possible?
- Which blockchains let you use a P-256 key as an account key? (Tezos is one: look up its `tz3` addresses.)
- The NSA's 2015 guidance (*CNSA*) asked US national security systems to move from P-256 to P-384. Why?

### Card 3: Ed25519

- Who designed Curve25519 and Ed25519, and what were the design goals? How were its numbers chosen?
- Ed25519 signing is deterministic and its formulas have no special cases. Why does this make it harder to get wrong than ECDSA?
- Which blockchains use it? (Start with Solana, Cardano, Algorand and Stellar.)
- Bitcoin was launched in 2009. When was Ed25519 published? Could Bitcoin have used it?
- Ed25519's curve has a **cofactor** of 8: the number of points is 8 times a prime. What went wrong in Monero in 2017 because of this? (Search *Monero key image bug*.)

### Card 4: BN254

- BN254 is **pairing-friendly**. What is a pairing, and what can you do with one that you can't do on an ordinary curve? (Two big answers: *BLS signatures* and *zk-SNARKs*.)
- Ethereum added cheap BN254 operations in 2017 (*EIP-196* and *EIP-197*). Why? What projects use them? (Search *Groth16 verifier*, *Tornado Cash*, *zk rollup*.)
- BN254 was designed to give 128 bits of security. In 2016 new attacks (search *Kim–Barbulescu* and *exTNFS*) reduced the estimate to about 100 bits. The attack does not work on the curve directly. What does a pairing let an attacker move the problem into?
- Zcash used BN254 at launch and then moved away from it. When and why?
- If it is weaker than planned, why is BN254 still so widely used on Ethereum today?

### Card 5: BLS12-381

- Who designed it, for which project, and why? (Search *Sean Bowe* and *Zcash Sapling*.)
- Ethereum's proof-of-stake validators sign with **BLS signatures** on this curve. What is **signature aggregation**, and why does it matter when there are hundreds of thousands of validators?
- How large are its public keys and signatures? How does that compare with secp256k1?
- Verifying a pairing is much slower than verifying an ECDSA signature. Why is that acceptable for Ethereum's consensus?
- Ethereum added BLS12-381 operations for smart contracts in 2025 (*EIP-2537*, in the *Pectra* upgrade). Why might a new project now choose it over BN254?

### Every expert

Also answer this for your curve: a large enough **quantum computer** could run *Shor's algorithm*. What would that do to your curve? (We come back to this in a later session on post-quantum signatures.)

---

## Part D: Pick a curve

Your lecturer will give each team **two** of the scenarios below. For each one, choose a curve (or more than one, or none) and a signature scheme. Write your answer and **two reasons** in `CURVES.md`. Then present one scenario to the class in 1 minute. Other teams should challenge your choice.

1. **Passkey wallet.** A wallet that lets users approve Ethereum payments with Face ID or a fingerprint, using the secure chip already in their phone. No seed phrase.
2. **Bitcoin hardware wallet.** A small device that must work with existing Bitcoin and Ethereum wallets and addresses.
3. **A brand new blockchain.** You are designing a new layer-1 chain in 2026. You want fast verification, small signatures and an implementation that is hard to get wrong.
4. **A million validators.** Every 12 seconds, hundreds of thousands of validators must each sign the same block, and every node must check all of those signatures quickly.
5. **Private payments on Ethereum.** A smart contract must check a zero-knowledge proof on chain, as cheaply as possible, today.
6. **A regulated bank.** A bank is building a settlement system. Its auditors require algorithms approved by government standards, and its keys must live in certified hardware security modules (HSMs).
7. **Land registry.** A government records land ownership on a blockchain. The signatures must still be trustworthy in **2060**.
8. **Your Session 1 chain.** You are adding signed transactions to the chain you built in Session 1 (you will do this in Part 3). Which curve will your team use?

Questions for the whole class:
- In which scenarios did teams disagree? Was the disagreement about facts, or about what mattered most?
- Did any scenario have no good answer from the five curves?
- Make a class list: **which curves would you still recommend for a new system in 2026, and which would you avoid?** For each one you would avoid, what changed: the mathematics, the attacks, the hardware, the standards, or our trust in who chose the numbers?

---

## Part E: Signatures that add up (stretch)

Pairing-friendly curves allow **BLS signatures**. Many signatures on the same message can be **aggregated** into one signature that is as small as a single signature. This exercise uses `py_ecc`, the Ethereum Foundation's Python library, on BLS12-381. It is the same scheme Ethereum validators use.

```python
import os
from py_ecc.bls import G2ProofOfPossession as bls

private_key = bls.KeyGen(os.urandom(32))
public_key = bls.SkToPk(private_key)
signature = bls.Sign(private_key, b"ATU|block-42")

aggregate = bls.Aggregate([signature_1, signature_2, ...])
ok = bls.FastAggregateVerify([public_key_1, public_key_2, ...], b"ATU|block-42", aggregate)
```

1. Write `bls_demo.py`. Make 5 key pairs, one for each member of your team. Have all 5 sign the same message, aggregate the signatures and verify the aggregate.
2. Print the size of one public key, one signature and the aggregate signature. Compare them with 5 separate secp256k1 signatures.
3. Check that verification fails if you leave one public key out, or if one person signs a different message.
4. Time one `FastAggregateVerify`. Compare it with one secp256k1 verify from Part A.
5. Now look at BN254. `py_ecc.bn128` has the points `G1` and `G2`, a `multiply` function and a `pairing` function. A pairing `e` has the property:
    ```
    e(a × G2, b × G1) = e(G2, G1) ** (a × b)
    ```
    Check this in Python for two small numbers `a` and `b`. (Each pairing takes a few seconds in pure Python.) This one equation is what lets a verifier check that hidden values are related, without learning them.

Questions:
- Why is the aggregate the same size as one signature? Why is this useful in a block signed by many validators?
- The scheme is called *ProofOfPossession*. Search for the **rogue key attack** on BLS aggregation. What could a dishonest validator do, and how does a proof of possession stop it?
- Can you aggregate ordinary ECDSA signatures in the same way? (Bitcoin's Schnorr signatures can be combined using a protocol called *MuSig2*. How is that different?)

---

## Deliverables

In your team repository, merged into `main` through pull requests:
1. `sig/curves.py` with timings, and the size and speed table in `sig/CURVES.md` (Part A)
2. `find_private_key` and your team's timing table and extrapolation to 256 bits (Part B)
3. The completed curve comparison table, with sources (Part C)
4. Your answers for your two scenarios (Part D)
5. (Stretch) `sig/bls_demo.py` with its output (Part E)
6. Your group's answers to the questions, added to `sig/ANSWERS.md`

## Next

Continue to [part3-transactions.md](./part3-transactions.md).
