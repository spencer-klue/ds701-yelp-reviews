# Git Workflow

This document describes how the team uses git in this repository. The commands work in the terminal on macOS and Linux.

## 1. Key terms

| Term | What it does | Visible to the team |
| --- | --- | --- |
| Save | Writes the file to the member's own disk. | No |
| Commit | Records a snapshot of chosen files in the member's local copy of the repository. | No |
| Push | Sends local commits to GitHub. | Yes |
| Pull | Brings the team's commits from GitHub into the local copy. | Not applicable; it only changes the local copy |

Work reaches the team only after a push.

## 2. One-time setup

1. Set the name and email that git attaches to each commit:

   ```
   git config --global user.name "First Last"
   git config --global user.email "name@example.com"
   ```

2. Accept the repository invitation sent by GitHub.

3. Clone the repository. Copy the repository address from the Code button on the GitHub page, run `git clone` followed by that address, then enter the folder:

   ```
   cd ds701-yelp-reviews
   ```

4. Create the environment and install the requirements:

   ```
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

5. Select `.venv/bin/python` as the notebook kernel. If `.venv` is not listed, reload the editor.

## 3. Starting a notebook

Copy `notebooks/template.ipynb` into `notebooks/eda/` or `notebooks/modeling/`:

```
cp notebooks/template.ipynb notebooks/eda/eda_spencer.ipynb
```

The template itself is not renamed or moved.

File names use lowercase letters and underscores, with no spaces or parentheses. Patterns:

- `eda_<name>.ipynb`
- `q1_<topic>_<name>.ipynb`

## 4. Updating a notebook

Edit the same file and commit again. A second copy under a new name is not saved; git keeps every earlier version.

## 5. Committing

Add each file by name, then commit with a short message:

```
git add notebooks/eda/eda_spencer.ipynb
git commit -m "Add exploratory notebook"
```

`git add .` and `git add -A` are avoided, because they add every changed file at once.

## 6. Pushing

1. Restart the kernel and choose Run All.
2. Save the notebook.
3. Commit (section 5).
4. Bring in the team's latest commits:

   ```
   git pull --rebase
   ```

5. Send the commits to GitHub:

   ```
   git push
   ```

Files are added through git on the command line, not through the upload button on the GitHub website.

## 7. Shared files

The following are changed only with team agreement:

- `src/data.py`
- `requirements.txt`
- `notebooks/template.ipynb`
- `README.md`
- `QUESTIONS.md`
- `docs/`

`data/` is never committed.

## 8. Fixing common problems

| Problem | Command |
| --- | --- |
| Discard uncommitted changes in a file | `git restore notebooks/eda/eda_spencer.ipynb` |
| Remove a file from the next commit, keeping its changes | `git restore --staged notebooks/eda/eda_spencer.ipynb` |
| Correct the message of the latest commit, before it is pushed | `git commit --amend -m "Corrected message"` |
| Push is rejected | `git pull --rebase`, then `git push` |
| Conflict reported | Stop and message the group before running anything else. |
| Check the current state | `git status` |
| List the five most recent commits | `git log --oneline -5` |
