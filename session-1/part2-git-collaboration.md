# Part 2: Collaborating with Git and GitHub

Later in the course you will build blockchain projects in teams. In this part you will set up a shared repository with your teammates and practise the workflow you will use for the rest of the course: **branch → commit → push → pull request → review → merge**.

> Form a team of **5 people** before you start. Your team will use **one** shared repository. Decide whose repository from Part 1 it will be: that person is the **repository owner** (Person A). Everyone else is a **collaborator** (Person B, C, D, E) and connects to Person A's repository.

## 2.1 Configure Git (everyone)

Git labels every commit with your name and email. In your Codespace terminal:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Check it worked:

```bash
git config --global --list
```

> In a Codespace, Git authentication with GitHub is handled for you, so you do not need to set up SSH keys or tokens.

## 2.2 Choose the team repository (Person A)

The team uses Person A's repository from Part 1 (1.2). There is no need to create a new one, and no one should fork it.

Optionally, rename it to something like `blockchain-team-<team-name>` under **Settings → General → Repository name**.

Everyone else keeps their own Part 1 repository for personal practice, but all team work from now on happens in Person A's repository.

## 2.3 Add your teammates (Person A)

1. In the team repository, go to **Settings → Collaborators**.
2. Click **Add people** and enter each teammate's GitHub username.
3. Each teammate must **accept the invitation**. It arrives by email, and also appears on GitHub under the bell icon or at `github.com/<owner>/<repo>/invitations`.

## 2.4 Open the team repository in a Codespace (everyone)

Each team member opens their **own** Codespace on the team repository:

- Go to the team repository on GitHub.
- Click **<> Code → Codespaces → Create codespace on main**.

Everyone now has their own copy of the code to work on. GitHub holds the shared copy that you all push to and pull from.

Question: You now have more than one Codespace. Which one should you stop when you are done? (Hint: all of them.)

## 2.5 Your first contribution: a branch and a pull request (everyone)

Do not push directly to `main`. Each change goes on its own **branch** and enters `main` through a **pull request (PR)**.

1. Make sure you have the latest version of `main`:
    ```bash
    git checkout main
    git pull
    ```

2. Create a branch for your work:
    ```bash
    git checkout -b add-<your-name>
    ```

3. Create a file in a `team/` directory called `<your-name>.md` containing:
    - Your name and GitHub username
    - One thing you already know about blockchains
    - One thing you would like to learn on this course

4. Stage, commit and push your branch:
    ```bash
    git status
    git add team/<your-name>.md
    git commit -m "Add <your-name> profile"
    git push -u origin add-<your-name>
    ```

5. On GitHub, you will see a banner offering to **Compare & pull request**. Click it, write a short description and click **Create pull request**.

## 2.6 Review and merge (everyone)

1. Open a **teammate's** pull request (not your own).
2. Go to the **Files changed** tab and read their changes.
3. Leave at least one comment, for example a question or a suggestion.
4. Click **Review changes → Approve**, then **Merge pull request**.

Once your PR is merged, update your local `main`:

```bash
git checkout main
git pull
ls team/
```

You should see a file for every member of your team.

> **Optional (Person A):** Under **Settings → Branches**, add a branch protection rule for `main` that requires a pull request with one approval before merging. This is common practice in real projects.

## 2.7 Create and resolve a merge conflict (in pairs)

A **merge conflict** happens when two people change the same lines of the same file. Git cannot decide which version is correct, so it asks you to choose. You will run into conflicts when working in a team, so it is worth practising.

1. **Both people**, starting from an up-to-date `main`:
    ```bash
    git checkout main
    git pull
    ```

2. **Both people** create a branch:
    ```bash
    git checkout -b edit-readme-<your-name>
    ```

3. **Both people** edit the **same line** of `README.md`, for example by changing the first heading to a different team name. Commit and push:
    ```bash
    git add README.md
    git commit -m "Change team name in README"
    git push -u origin edit-readme-<your-name>
    ```

4. Both people open a pull request. **Merge the first one.** The second PR will now report a conflict.

5. The second person resolves the conflict locally:
    ```bash
    git checkout main
    git pull
    git checkout edit-readme-<your-name>
    git merge main
    ```

6. Open `README.md`. Git has marked the conflict like this:
    ```
    <<<<<<< HEAD
    # Your version
    =======
    # Their version
    >>>>>>> main
    ```
    Decide what the final text should be, delete the markers, and save. VS Code also shows **Accept Current / Accept Incoming / Accept Both** buttons above the conflict.

7. Commit the resolution and push:
    ```bash
    git add README.md
    git commit -m "Resolve merge conflict in README"
    git push
    ```

8. The pull request on GitHub should now be mergeable. Review and merge it.

Question: How could your team organise its work to make merge conflicts less likely?

## 2.8 Questions to discuss with your team

- What is the difference between `git commit` and `git push`?
- What is the difference between `git pull` and `git fetch`?
- Why do we use branches and pull requests instead of everyone pushing to `main`?
- A blockchain is often described as a distributed, append-only ledger. Git is also a distributed system of linked commits, where each commit references the hash of its parent. In what ways are Git and a blockchain similar? In what important ways are they different? (Think about who is allowed to write, how agreement is reached, and whether history can be rewritten.)

## 2.9 Checkpoint

Your team should now have:
- A shared repository with every member added as a collaborator
- A `team/` directory with a file from every member, each added through a merged pull request
- At least one merge conflict that was resolved and merged

Return to the [session README](./README.md) and check off the checkpoint list, then continue to [part3-proof-of-work.md](./part3-proof-of-work.md).
