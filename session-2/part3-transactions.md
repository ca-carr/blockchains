# Part 3: Signed Transactions and Tracking Money

In Part 1 you signed text strings. A payment is also just a message, for example *"send 10 coins from me to group 5"*. If the sender signs it, anyone can check that the sender really asked for it.

A signature alone is not enough, though. Before accepting a payment, the network also needs to answer:
- **Does the sender actually have the money?**
- **Where did that money come from in the first place?**
- **Has this exact payment already been made?**
- **Has the sender already spent the same money somewhere else?**

There is no bank to ask. Every participant must be able to answer these questions for themselves, using only public data. In this part your group will build a small **ledger** that does this, first in the style of Ethereum (**accounts**) and then in the style of Bitcoin (**unspent outputs**).

Keep working in the `sig/` directory, or create a new `ledger/` directory that reuses your key and signing code from Parts 1 and 2. You may use the curve your team chose in Part 2, scenario 8, but the test vectors below use secp256k1.

## Learning outcomes

By the end of this part, you should be able to:
- Represent a transaction as data and sign it reliably
- Explain where money comes from in a blockchain
- Validate transactions against a ledger of balances
- Explain and prevent replay attacks and double spends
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

To sign it, we must first turn it into bytes. Python dictionaries can be printed in many ways, with different key orders and spacing, and each version would give a different signature. Everyone must agree on **one** exact form, called the **canonical** form. Use:

```python
json.dumps(tx, sort_keys=True, separators=(",", ":"))
```

A signed transaction is then the transaction plus its signature:

```python
signed_tx = {"tx": tx, "signature": "<hex>"}
```

Write functions to:
- `sign_transaction(tx, private_key)`: return a signed transaction
- `verify_transaction(signed_tx)`: return `True` if the signature is valid for the `from` public key

Notice that the verifier gets the public key from the transaction itself. The transaction says who it is from, and the signature proves it.

Test with this transaction, signed by the lecturer's demo key. Its canonical form is:

```
{"amount":10,"from":"0270c23382aa04ac7d3bf7aced1a42cde1609026e64fa2a015229cc01e1f507fc4","to":"02c5ee688f0251fdc5cfd9cb7a95da9639bec3c1485201fcd9a7450731de9f653b"}
```

and its signature is:

```
275f0c8e61ba50846833094a422226d38a54e5f8579b8438998941118c3bdcf2ebb037a28db0084d507b8c11746e12503c981a7735729b721968a659fe414d36
```

1. Check that your `verify_transaction` accepts it.
2. Change the amount to `1000` and check that it is rejected.
3. Build the same dictionary with the keys in a different order, for example `to`, `amount`, `from`. Does it still verify? Now try `json.dumps(tx)` without `sort_keys` and `separators`. What happens?

Questions:
- Why must the sender sign the `to` field as well as the `amount`? What could an attacker do if they didn't?
- Why are amounts whole numbers rather than decimals like `10.5`? (Hint: try `0.1 + 0.2` in Python. Bitcoin counts in *satoshis* and Ethereum in *wei*.)

---

## Part B: A ledger of balances

A valid signature shows that the sender **asked** for the payment. It does not show that they can **afford** it. For that, the system needs to know everyone's balance.

### Where does the money come from?

Money cannot appear from nowhere, or anyone could pay themselves. In our system, money only exists if it was there at the start. We call this the **genesis allocation**. For example:

```python
genesis = {
    "<group 1 public key>": 100,
    "<group 2 public key>": 100,
    ...
}
```

Write a `Ledger` class (or a set of functions) that:
- Starts from a genesis allocation
- Has `balance(public_key)`, which returns `0` for any key it has never seen
- Has `apply(signed_tx)`, which **accepts** or **rejects** a transaction, with a reason

`apply` should only accept a transaction if:
1. The signature is valid
2. The amount is a positive whole number
3. The sender's balance is at least the amount

If the transaction is accepted, move the amount from the sender to the recipient. If it is rejected, change nothing.

Test it. Create a genesis allocation that gives one of your own keys 100 coins and a second key 0 coins. Then check that the ledger:
- ✅ Accepts a payment of 30 from the first key to the second
- ❌ Rejects a payment of 500 (not enough money)
- ❌ Rejects a payment with a bad signature
- ❌ Rejects a payment of `-50` from the first key to the second

Questions:
- Why does rule 2 matter? What would a payment of `-50` do if you forgot it?
- After all of your tests, what is the **total** of every balance in the ledger? Should it ever change?
- In Bitcoin, new coins are created as a reward for the miner of each block. Where in your system could you add a rule like this? Who should be allowed to create new money?

---

## Part C: Replays and the nonce

In Part 1, Part D, you saw that a signed message can be sent again and it is still valid. Try this with your ledger:

1. Send 10 coins from key A to key B, and apply it.
2. Apply **the exact same signed transaction** again.

Your ledger will accept it twice, so B has taken 20 coins with A's permission for only 10. This is a **replay attack**. B doesn't even need A's private key.

To fix this, every account has a **nonce**: a counter of how many transactions it has sent. Add a `nonce` field to every transaction:

```python
tx = {"from": ..., "to": ..., "amount": 10, "nonce": 0}
```

Extend your ledger so that:
- It stores the next expected nonce for each account, starting at `0`
- `apply` rejects a transaction unless its nonce equals the sender's expected nonce
- After an accepted transaction, the sender's expected nonce goes up by one

Then repeat the replay and check that the second copy is rejected.

Questions:
- Why must the nonce be **inside** the signed data rather than added afterwards?
- Why does each account have its own nonce, rather than there being one global counter?
- A sends nonce 0 and nonce 1 at almost the same time, but the network receives nonce 1 first. What happens? Is this good or bad?
- This is the same word as the nonce in proof of work, but used for a different job. What does each one do?

---

## Part D: The UTXO model

Your ledger stores a **balance** for each account. This is the **account model**, used by Ethereum. Bitcoin uses a different approach, called **UTXO** (unspent transaction output). There are no balances. Instead the ledger stores a set of **coins**, and each coin has an owner and an amount.

Think of it like cash in a wallet. To pay someone 30 when you hold a 100 coin, you hand over the whole 100 coin and receive 70 back as **change**.

A UTXO transaction lists:
- **Inputs**: references to existing unspent coins, by the ID of the transaction that created them and their position
- **Outputs**: the new coins being created, each with an owner and an amount

```python
tx = {
    "inputs":  [{"txid": "<hash of earlier tx>", "index": 0}],
    "outputs": [
        {"to": "<recipient public key>", "amount": 30},
        {"to": "<my own public key>", "amount": 70},
    ],
}
```

A transaction's ID (`txid`) is the SHA-256 of its canonical form. The genesis allocation becomes a set of starting coins.

Build a UTXO ledger. It should accept a transaction only if:
1. Every input refers to a coin that exists and is **unspent**
2. Every input coin belongs to the signer
3. The signature is valid
4. The total of the outputs is not more than the total of the inputs

When a transaction is accepted, remove its input coins from the unspent set and add its output coins.

Test it with the same scenarios as Parts B and C: a valid payment with change, an overspend, a bad signature and a replay. Then try a **double spend**: create two different transactions that spend the same coin, to two different recipients.

Questions:
- Your UTXO ledger has no nonce. How does it still stop replays?
- How do you work out someone's **balance** in the UTXO model?
- What should happen if the outputs total **less** than the inputs? (In Bitcoin, the difference is the *transaction fee*, and it goes to the miner.)
- Give one advantage of each model. Which one did you find easier to build?

---

## Part E: A class ledger

So far each group has kept its own ledger. Now the whole class will share one list of transactions. Use the **account model** from Parts B and C.

1. Your lecturer will publish a genesis allocation that gives every group's public key from Part 1 the same number of coins, and a shared place for transactions, for example a file in a class repository.
2. Send some coins to two or three other groups by adding signed transactions to the shared list. Use the correct nonces.
3. Try to cheat at least once. For example, replay someone else's transaction, overspend, or edit the amount in another group's transaction.
4. Each group downloads the full list and runs it through **its own** ledger, in order, starting from the genesis allocation.
5. Compare your final balances with the other groups. Do you all agree?

Questions:
- No group was in charge, but you all reached the same balances. What did you need to agree on for this to work?
- If two groups disagree, how would you find out why?
- Suppose a group adds two transactions that spend the same coins. The order of the list decided which one was accepted. In a real network, who decides the order? How does this connect to the chain of blocks you built in Session 1?

---

## Part F: Putting transactions into blocks (stretch)

In Session 1, Part E, your blocks contained no data. Now put transactions in them.

1. Change your block format so that each block contains a list of signed transactions. Include a hash of the transaction list in the string that is hashed during mining, for example:
    ```
    ATU|group-XX|<previous_hash>|<transactions_hash>|<nonce>
    ```
    where `<transactions_hash>` is the SHA-256 of the canonical JSON of the transaction list.
2. Mine a chain of at least 3 blocks containing transactions from Part E.
3. Write a chain verifier that checks the proof of work and the links, as in Session 1, **and** rebuilds the ledger by applying every transaction in every block, in order, from the genesis allocation. Reject the chain if any transaction is invalid.
4. Add a **mining reward**: the first transaction in each block may create a fixed number of new coins for the miner, with no sender and no signature. Make sure your verifier only allows one such transaction per block, and only for the fixed amount.
5. Tamper with a transaction in block 1 and run the chain verifier. What does it report?

Questions:
- Why include a hash of the transactions in the mined string, rather than just storing the transactions next to the block?
- Your verifier rebuilds every balance from the beginning. Bitcoin's chain is hundreds of gigabytes. How might a real node avoid redoing all that work every time?
- An attacker pays a shop, waits for the shop to see the payment in a block, then mines a longer chain where that payment never happened. What is this attack called, and why do merchants wait for several blocks before trusting a payment?

---

## Deliverables

In your team repository, merged into `main` through pull requests:
1. `sign_transaction` and `verify_transaction`, with the results of the Part A test vector
2. An account-model ledger with genesis, balances and nonces, and tests for each accept and reject case (Parts B and C)
3. A UTXO ledger with tests, including a double spend (Part D)
4. Your group's signed transactions in the class ledger, and your final balances (Part E)
5. (Stretch) A chain of blocks containing transactions, and a chain verifier that rebuilds the ledger (Part F)
6. Your group's answers to the questions, added to `ANSWERS.md`
