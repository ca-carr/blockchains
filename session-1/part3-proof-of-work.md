# Part 3: Proof of Work

Blockchains such as Bitcoin use **proof of work** to decide who gets to add the next block. To win, a miner must find a number (a **nonce**) that makes the block's hash meet a target. Finding that number is slow, but anyone can check it with a single hash.

In this part your group will build a small proof-of-work system in Python: a **verifier**, a **solver**, an adjustable **difficulty**, and finally a **chain** of linked blocks.

Do this in your **team repository** from Part 2, using the branch and pull request workflow you have just practised. Use one branch and one pull request for each part.

## The challenge

> Find a non-negative integer nonce such that the SHA-256 digest of the following exact UTF-8 string starts with **four hexadecimal zeros**:
>
> ```
> ATU|group-XX|<nonce>
> ```
>
> Replace `XX` with your two-digit group number. Use decimal nonce digits, with no spaces or newline.

For example, group 7 with nonce `123` hashes the string `ATU|group-07|123`.

***Note: the steps below leave out detail on purpose, so that you can work it out.***
- Work together
- Read documentation
- Ask your colleagues for help
- Use tools, such as AI, but make sure your group can explain every line of your code
- Ask the lecturer for help

## Learning outcomes

By the end of this part, you should be able to:
- Set up and use a Python virtual environment
- Compute and compare SHA-256 digests in Python
- Explain why proof of work is hard to solve but easy to verify
- Measure how difficulty affects the time needed to find a solution
- Explain how linking blocks by their hashes makes a chain tamper-evident

---

## Part A: Set up a Python environment

1. In your team repository's Codespace, create a `pow/` directory. Copy into it the files [`starter.py`](./pow/starter.py), [`requirements.txt`](./pow/requirements.txt) and [`.gitignore`](./pow/.gitignore) from the course repository's `session-1/pow/` directory.

2. Create and activate a **virtual environment**:
    ```bash
    cd pow
    python3 -m venv .venv
    source .venv/bin/activate
    ```
    Your terminal prompt should now start with `(.venv)`. Run `source .venv/bin/activate` again in each new terminal.

3. Install the requirements:
    ```bash
    pip install -r requirements.txt
    ```

4. Run the starter file:
    ```bash
    python starter.py
    ```
    It prints the SHA-256 digest of a sample message and then exits.

5. Commit `starter.py`, `requirements.txt` and `.gitignore`, but **not** `.venv/`. Check with `git status` before you commit.

Questions:
- What is a virtual environment, and why should we use one instead of installing packages system-wide?
- Why is `.venv/` in `.gitignore`?
- Why does the starter call `.encode("utf-8")` before hashing?

---

## Part B: Build a verifier

Create `verify.py`. Given a group number and a nonce, it should:
- Build the exact challenge string
- Compute its SHA-256 digest
- Print the string and the digest
- Report whether the digest is a **valid** solution (starts with `0000`)

Test your verifier with this example for a group that doesn't exist, **group 00**:

| String | Valid? |
|--------|--------|
| `ATU\|group-00\|21986` | ✅ yes: digest `0000cdfdf20a…` |
| `ATU\|group-00\|21985` | ❌ no |

Things to get right:
- The group number must always be **two digits** (`07`, not `7`).
- There are no spaces and no trailing newline. A single extra character changes the digest completely.

Questions:
- How many hashes does your verifier compute to check one nonce?
- Try `ATU|group-00|21986 ` (with a trailing space). What happens to the digest? What property of hash functions does this show?

---

## Part C: Build a solver

Create `solve.py`. Given your group number, it should search for a nonce that solves the challenge, then print:
- The nonce
- The full string
- The digest
- How many attempts it took

Then:
1. Find the nonce for **your** group.
2. Check it with your verifier from Part B.
3. **Swap with another group.** Give them your group number and nonce, and use your verifier to check theirs. Do they agree?

Questions:
- Did you find the *only* solution, or just *one* solution? How could you find another?
- Is there a faster way to find a valid nonce than trying values? Why or why not?
- The solver and verifier differ hugely in the work they do. Why is that difference the whole point of proof of work?

---

## Part D: Adjustable difficulty and timing

So far the target has been fixed at four zeros. Change your solver and verifier so that the **number of leading hex zeros** (the *difficulty*) can be set, for example as a command-line argument or a function parameter.

Then measure how long the solver takes at each difficulty (use `time.perf_counter()`). Fill in a table like this:

| Difficulty (leading zeros) | Nonce found | Attempts | Time (s) |
|----|----|----|----|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |

Start at 1 and work upwards. Stop when a single run takes more than a couple of minutes. Press `Ctrl+C` to stop a run.

Optional: plot difficulty against attempts (or time) using `matplotlib`. Try a log scale on the y-axis.

Questions:
- Each hex character has 16 possible values. On average, how many attempts should difficulty *d* take? Do your results match?
- Why do your attempt counts not exactly match the average? Run the same difficulty for a few different groups and compare.
- How long would difficulty 8 take on your machine? Difficulty 12?
- Bitcoin adjusts its difficulty about every two weeks to keep blocks roughly 10 minutes apart. Why does it need to do this?
- Is "number of leading hex zeros" a fine-grained way to set difficulty? How could you make it finer?

---

## Part E: Add a previous hash (build a chain)

In a real blockchain, each block contains the hash of the **previous** block. Extend the challenge string to include it:

```
ATU|group-XX|<previous_hash>|<nonce>
```

where `<previous_hash>` is the 64-character hex digest of the previous block.

1. **Genesis block:** for the first block, use 64 zeros as the previous hash.
2. **Mine a chain:** use your solver to mine a chain of at least **5 blocks**. Each block's previous hash is the digest of the block before it. Store the chain, for example as a list or a JSON file, with each block's previous hash, nonce and digest.
3. **Verify the chain:** extend your verifier so that it checks a whole chain:
    - Every block meets the difficulty target
    - Every block's previous hash equals the digest of the block before it
    - The first block's previous hash is the genesis value
4. **Tamper with it:** change the nonce (or any other field) of block 2 in your stored chain and run the chain verifier again. What does it report? What would you have to do to make the tampered chain valid again?
5. **Swap chains with another group** and verify each other's chains.

Questions:
- Why does changing one early block affect every block after it?
- Suppose an attacker wants to rewrite block 2 of a 100-block chain. How much work would they need to do compared with the honest miners? How does this relate to the security of Bitcoin?
- Our blocks don't contain any data, such as transactions. Where would data go in the string, and what would happen to the hash if someone altered a transaction?
- If two groups each mine a different valid block on top of the same previous block, which one is "the" chain? How does Bitcoin decide?

---

## Deliverables

In your team repository, merged into `main` through pull requests:
1. `pow/starter.py`, `pow/requirements.txt` and `pow/.gitignore` (Part A)
2. `pow/verify.py`, and the valid nonce for your group (Parts B and C)
3. `pow/solve.py` with adjustable difficulty, and your timing table (Part D)
4. Your chain of at least 5 blocks, and a chain verifier (Part E)
5. A `pow/ANSWERS.md` with your group's answers to the questions

When you are done, tell the lecturer!
