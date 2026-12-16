# Session 2: Digital Signatures

In Session 1 you built a chain of blocks secured by proof of work. Those blocks contained no data. In this session you will add the data a blockchain holds: **transactions**.
A transaction needs authentication, and the system must keep track of who owns what.

In this session you will:
1. Generate a key pair and use it to sign and verify messages.
2. Compare elliptic curve schemes used by blockchains and other applications, and decide which you would choose.
3. Turn signed messages into signed transactions that send money.
4. Decide where money comes from and how the system tracks who owns it.
5. Prevent people from spending money they don't have, or replaying the same payment.

Work together in your **group repository** from Session 1, using one branch and one pull request for each part.

## Parts

Work through these in order:

| Part | Description |
|------|-------------|
| [part1-signing-messages.md](./part1-signing-messages.md) | Generate keys, sign and verify text strings, detect tampering and swap signed messages with another group |
| [part2-choosing-a-curve.md](./part2-choosing-a-curve.md) | Compare secp256k1, P-256, Ed25519, BN254 and BLS12-381, attack a toy curve and pick a curve for real scenarios |
| [part3-transactions.md](./part3-transactions.md) | Sign transactions, keep a ledger of balances, prevent replays, and compare the account and UTXO models |

## How to approach these exercises

- Work together. Most of this session is designed to be done in pairs or small groups.
- Read the documentation when you get stuck.
- Ask your colleagues for help.
- Use tools or the internet to guide you.
- If really stuck, ask the module convenor for help.
- Before each commit, ask yourself: is my private key in it? Check with `git status`.

## Answers

There are questions in each part. You must submit an answers sheet, which can just be a simple text editor document, to the module convenor before the next session. Make sure to include your group number. You can also add your answers to `sig/ANSWERS.md` in your repository.
