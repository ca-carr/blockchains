# Part 1: Setting Up Your Development Environment

We will use **GitHub Codespaces** for development. A Codespace is a full development environment (VS Code, a terminal, Python, Node.js, Git) that runs in the cloud. You can use it on any machine with a browser, and everyone in the class gets the same setup.

## 1.1 Sign up for GitHub

- Go to [github.com](https://github.com) and create a free account if you don't already have one.
- Use a username you would be happy to show a future employer. Your GitHub profile can act as a portfolio.

> Students can apply for the [GitHub Student Developer Pack](https://education.github.com/pack). It gives you extra free Codespaces hours and other tools.

## 1.2 Fork the course repository

- Navigate to the course repository (your lecturer will provide the link).
- Click the **Fork** button to create your own copy of the repository under your account.

Question: What is the difference between a *fork* and a *clone*? Why might we want a fork here?

## 1.3 Open a Codespace

- Go to your forked repository on GitHub.
- Click the green **<> Code** button and select the **Codespaces** tab.
- Click **Create codespace on main**.

This opens VS Code in your browser, with a file explorer on the left and a terminal at the bottom. If the terminal is not visible, open it with **Terminal → New Terminal**.

## 1.4 Check your environment

In the terminal, check that the tools we need are installed:

```bash
git --version
python3 --version
node --version
npm --version
```

Each command should print a version number. Then make sure the environment is up to date:

```bash
sudo apt-get update
sudo apt-get upgrade
```

Press `y` when prompted.

Finally, check where you are in the file system:

```bash
pwd
ls
```

Your repository lives in `/workspaces/<your-repository-name>`.

## 1.5 (Optional) Use VS Code Desktop

If you prefer working in the native VS Code application on your laptop rather than the browser, you can connect your local editor to the cloud environment.

- Download and install [Visual Studio Code](https://code.visualstudio.com/).
- Install the [GitHub Codespaces Extension](https://marketplace.visualstudio.com/items?itemName=GitHub.codespaces).
- With your browser Codespace (from 1.3) running:
    - Click the **Menu** icon (three horizontal lines) in the top left of the browser editor.
    - Select **Open in VS Code Desktop** and allow the browser permission to launch the application.

## ⚠️ Important Note on Usage Limits

GitHub Codespaces is free for personal accounts, but it has monthly limits. To avoid using up your quota: **always stop your Codespace when you are done working for the day.**

- **To stop:** Go to [github.com/codespaces](https://github.com/codespaces), find your active codespace, click the three dots (`...`), and select **Stop codespace**.
- **To resume:** Go to the same page and click on the codespace name. Your files are kept while the codespace is stopped.

> **Free Tier Limits:**
> - **Storage:** 15 GB-month (files stored)
> - **Compute:** 120 core-hours/month (time spent running)
>
> *Usage beyond these limits will be billed to your personal account.*

Inactive codespaces are deleted automatically after a period of time. **Anything you have not committed and pushed will be lost.** Part 2 covers how to commit and push.

## 1.6 Checkpoint

You should now have:
- A GitHub account
- Your own fork of the course repository
- A running Codespace with `git`, `python3` and `node` available

Continue to [part2-git-collaboration.md](./part2-git-collaboration.md).
