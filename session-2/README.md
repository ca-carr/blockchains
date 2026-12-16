# Session 2: Digital Signatures

In Session 1 you built a chain of blocks secured by proof of work. Those blocks contained no data. In this session you will add the most important kind of data a blockchain holds: **transactions**. A transaction must prove who sent it, and the system must keep track of who owns what.

In this session you will:
1. Generate a key pair and use it to sign and verify text messages.
2. Compare the elliptic curves used by blockchains, phones and the web, and decide which you would still choose.
3. Turn signed messages into signed transactions that send money.
4. Decide where money comes from and how the system tracks who owns it.
5. Stop people spending money they don't have, or spending the same money twice.

Work in your **team repository** from Session 1, using one branch and one pull request for each part.

## Parts

Work through these in order:

| Part | Description |
|------|-------------|
| [part1-signing-messages.md](./part1-signing-messages.md) | Generate keys, sign and verify text strings, detect tampering and swap signed messages with other groups |
| [part2-choosing-a-curve.md](./part2-choosing-a-curve.md) | Compare secp256k1, P-256, Ed25519, BN254 and BLS12-381, attack a toy curve, become a curve expert and pick a curve for real scenarios |
| [part3-transactions.md](./part3-transactions.md) | Sign transactions, keep a ledger of balances, prevent replays and double spends, and compare the account and UTXO models |

## How to approach these exercises

- Work together. Most of this session is designed to be done in pairs or small groups.
- Read the documentation when you get stuck.
- Ask your colleagues for help.
- Use tools, such as AI, but make sure you understand what each line of code does.
- Ask the lecturer for help.

## Checkpoint

Before you finish, make sure that:
- [ ] You can explain the difference between a private key and a public key
- [ ] Your verifier correctly accepts and rejects all of the test vectors in Part 1
- [ ] You have verified a signed message from another group
- [ ] You can explain why a 256-bit curve gives about 128 bits of security
- [ ] Your team has completed the curve comparison table in `sig/CURVES.md`
- [ ] You can give one reason to use, and one reason to avoid, each of secp256k1, P-256, Ed25519, BN254 and BLS12-381
- [ ] Your ledger rejects a transaction with a bad signature, an overspend and a replay
- [ ] You can explain the difference between the account model and the UTXO model
- [ ] No private key has been committed to your repository
