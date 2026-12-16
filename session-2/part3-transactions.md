# Part 3: Signed Transactions and Tracking Money

In Part 1 you signed text strings. A payment is also just a message, for example *"send 10 coins from me to group 5"*. If the sender signs it, anyone can check that the sender really asked for it.

A signature alone is not enough, though. Before accepting a payment, the network also needs to know:
- **Does the sender actually have the money?**
- **Where did that money come from in the first place?**
- **Has this exact payment already been made?**

There is no bank to ask. Every participant must be able to answer these questions for themselves, using only public data. In this part your group will build a small **ledger** that does this.

Keep working in the `sig/` directory, or create a new `ledger/` directory that reuses your key and signing code from Part 1. The test vector below uses secp256k1.

## Learning outcomes

By the end of this part, you should be able to:
- Represent a transaction as data and sign it reliably
- Validate transactions against a ledger of balances
- Explain and prevent replay attacks
- Compare the account model and the UTXO model

---

## Part A: A transaction is signed data

A transaction in our system is a small dictionary. The `from` and `to` fields are compressed public keys, as hex:

```python
tx = {
    "from": "<sender public key>",
    "to": "<recipient public key>",
    "amount": 10,
}
```

To sign it, we must first turn it into bytes. Python can turn the same dictionary into text in many ways, with different key orders and spacing, and each version would give a different signature. Everyone must agree on **one** exact form, called the **canonical** form. Use:

```python
json.dumps(tx, sort_keys=True, separators=(",", ":"))
```

A signed transaction is the transaction plus its signature:

```python
signed_tx = {"tx": tx, "signature": "<hex>"}
```

Write two functions:
- `sign_transaction(tx, private_key)`: returns a signed transaction
- `verify_transaction(signed_tx)`: returns `True` if the signature is valid for the `from` public key

The verifier gets the public key from the transaction itself. The transaction says who it is from, and the signature proves it.

Test with this transaction. Its canonical form is:

```
{"amount":10,"from":"0270c23382aa04ac7d3bf7aced1a42cde1609026e64fa2a015229cc01e1f507fc4","to":"02c5ee688f0251fdc5cfd9cb7a95da9639bec3c1485201fcd9a7450731de9f653b"}
```

and its signature is:

```
275f0c8e61ba50846833094a422226d38a54e5f8579b8438998941118c3bdcf2ebb037a28db0084d507b8c11746e12503c981a7735729b721968a659fe414d36
```

1. Run your `verify_transaction` on it.
2. Change the amount to `1000` and run it again.
3. Build the same transaction using `json.dumps(tx)` without `sort_keys` and `separators`, and run it again.

Questions:

1. What did your verifier say for the original transaction, for the amount changed to `1000`, and for the version built without `sort_keys` and `separators`? Explain each result.
2. Why must the sender sign the `to` field as well as the `amount`? What could an attacker do if they didn't?

---

## Part B: A ledger of balances

A valid signature shows that the sender **asked** for the payment. It does not show that they can **afford** it. For that, the system needs to know everyone's balance.

Money cannot appear from nowhere, or anyone could pay themselves. In our system, money only exists if it was there at the start. We call this the **genesis allocation**:

```python
genesis = {
    "<public key 1>": 100,
    "<public key 2>": 0,
}
```

Write a `Ledger` class that:
- Starts from a genesis allocation
- Has `balance(public_key)`, which returns `0` for any key it has never seen
- Has `apply(signed_tx)`, which **accepts** or **rejects** a transaction, with a reason

`apply` should only accept a transaction if:
1. The signature is valid
2. The amount is a positive whole number
3. The sender's balance is at least the amount

If the transaction is accepted, move the amount from the sender to the recipient. If it is rejected, change nothing.

Test it with two of your own keys, starting from the genesis above. Try a payment of 30 from key 1 to key 2, a payment of 500, a payment with a bad signature and a payment of `-50`.

Questions:

3. Your ledger was tested with a payment of 30, a payment of 500, a payment with a bad signature and a payment of `-50`. Which were accepted, and why was each of the others rejected?
4. What would a payment of `-50` do if your ledger did not check that the amount is positive?
5. In Bitcoin, new coins are created as a reward for the miner of each block. Who should be allowed to create new money in your system, and how?

---

## Part C: Replays and the nonce

A signed message is still valid if someone sends it again. Try this with your ledger:

1. Send 10 coins from key 1 to key 2, and apply it.
2. Apply **the exact same signed transaction** again.

To fix this, every account has a **nonce**: a counter of how many transactions it has sent. Add a `nonce` field to every transaction:

```python
tx = {"from": ..., "to": ..., "amount": 10, "nonce": 0}
```

Extend your ledger so that:
- It stores the next expected nonce for each account, starting at `0`
- `apply` rejects a transaction unless its nonce equals the sender's expected nonce
- After an accepted transaction, the sender's expected nonce goes up by one

Then repeat the replay.

Questions:

6. What happened to the balances when you applied the same transaction twice, before and after adding the nonce? Who could carry out this attack, and do they need the sender's private key?
7. Why must the nonce be **inside** the signed data rather than added afterwards?
8. This is the same word as the nonce in proof of work, but it does a different job. What does each one do?

---

## Part D: The UTXO model

Your ledger stores a **balance** for each account. This is the **account model**, used by Ethereum. Bitcoin uses a different approach, called **UTXO** (unspent transaction output). There are no balances. Instead the ledger stores a set of **coins**, and each coin has an owner and an amount.

Think of it like cash. To pay someone 30 when you hold a 100 coin, you hand over the whole coin and receive 70 back as **change**. A UTXO transaction lists its **inputs** (the existing coins it spends) and its **outputs** (the new coins it creates):

```python
tx = {
    "inputs":  [{"txid": "<hash of earlier tx>", "index": 0}],
    "outputs": [
        {"to": "<recipient public key>", "amount": 30},
        {"to": "<my own public key>", "amount": 70},
    ],
}
```

A transaction is only valid if every input is an unspent coin owned by the signer, and the outputs add up to no more than the inputs. Once a coin is spent, it is removed from the set.

You do not need to build this. Answer these questions:

9. There is no nonce in this model. How does it still stop replays?
10. How would you work out someone's **balance** in the UTXO model?
11. What should happen if the outputs total **less** than the inputs?
12. Give one advantage of each model.

---

## Deliverables

Add to your **answers sheet** your answers to every question in this part.

Your code also goes in your group repository, merged into `main` through pull requests: `sign_transaction`, `verify_transaction` and your `Ledger` with nonces.

## Next

That is the end of Session 2.
