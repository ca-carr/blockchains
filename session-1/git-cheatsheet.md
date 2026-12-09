# Git Cheat Sheet

## Daily workflow

```bash
git checkout main            # switch to main
git pull                     # get the latest changes from GitHub
git checkout -b my-feature   # create and switch to a new branch
# ... edit files ...
git status                   # what changed?
git diff                     # see exact changes
git add .                    # stage everything (or: git add path/to/file)
git commit -m "Describe what you did"
git push -u origin my-feature   # first push of a new branch
git push                        # later pushes
```

Then open a pull request on GitHub.

## Inspecting

```bash
git status                   # current branch and changed files
git log --oneline --graph    # commit history
git branch                   # list local branches (* marks the current one)
git branch -a                # include remote branches
git remote -v                # where you push/pull
```

## Undoing things

```bash
git restore --staged path/to/file   # unstage a file (keep your edits)
git restore --staged .              # unstage everything
git restore path/to/file            # discard local edits to a file (cannot be undone!)
git commit --amend -m "New message" # fix the last commit message (before pushing)
```

## Branches

```bash
git checkout -b new-branch   # create and switch
git checkout existing-branch # switch
git merge main               # bring main's changes into your current branch
git branch -d old-branch     # delete a merged local branch
```

## Common situations

- **"Nothing to commit"**: You either haven't changed anything or haven't saved the file. Check with `git status`.
- **Push rejected**: Someone else pushed first. Run `git pull`, fix any conflicts, then `git push` again.
- **Merge conflict**: Open the file, look for `<<<<<<<`, `=======` and `>>>>>>>`, keep the correct content, delete the markers, then `git add` and `git commit`.
- **Not sure?** Run `git status`. It usually tells you what to do next.
