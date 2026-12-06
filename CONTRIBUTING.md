# How to work in this repo

Read this once and keep it open while you do your Jira tickets.

## The rules

1. **Never push to `main`.**
2. **Always create your branch before you start working**, from an up-to-date `main`: run `git switch main`, then `git pull`, then `git switch -c ...`.
3. **Stay in sync with Jira.** Your ticket key starts your branch name, every commit message and your PR title. The examples below use `SCRUM-12`; use your own key.
4. **Open a Pull Request and never merge it yourself.** The instructor reviews and merges it.

## 1. One-time setup

1. Install **Git**, **VS Code** and **Python 3.12 or newer**.
2. Tell Git who you are. Use the email of your GitHub account:
   ```bash
   git config --global user.name "Your Full Name"
   git config --global user.email "you@example.com"
   ```
3. Create an SSH key and add it to GitHub (GitHub → Settings → SSH and GPG keys → New SSH key):
   ```bash
   ssh-keygen -t ed25519 -C "you@example.com"
   cat ~/.ssh/id_ed25519.pub        # copy all of this into GitHub
   ssh -T git@github.com            # should answer "Hi <username>!"
   ```
4. Accept the **GitHub** and **Jira** invitations you received by email.
5. Clone the repo:
   ```bash
   git clone git@github.com:TahaTehitah/nova-project.git
   cd nova-project
   ```

## 2. Workflow for every ticket

```bash
git switch main
git pull                                         # always start from the latest main
git switch -c SCRUM-12-short-description         # your ticket key + a few words

# ... make your change ...

git status                                       # check what changed
git add <file>
git commit -m "SCRUM-12 Short description"
git push -u origin SCRUM-12-short-description
```

Then:
1. In Jira, move your ticket to **In Progress**.
2. On GitHub, click **Compare & pull request**. Set the base to `main`, give it the title `SCRUM-12 Short description`, and click **Create pull request**.
3. Check that the CI check on your PR turns **green ✓**. If it is red, click it to see which test failed.
4. In Jira, open your ticket. Your branch, commits and PR should appear in the **Development** panel.
5. If you need more changes, commit and push again on the **same branch**. The PR updates by itself.

## 3. If your PR shows a conflict

Someone else's change was merged before yours. Bring their change into your branch:

```bash
git switch SCRUM-12-short-description
git fetch origin
git merge origin/main
```

Open the conflicting file. **Keep both changes** and delete the `<<<<<<<`, `=======` and `>>>>>>>` lines. Then:

```bash
git add <file>
git commit -m "SCRUM-12 Resolve conflict with main"
git push
```

## 4. Working on your endpoint

```bash
python -m venv .venv
.venv\Scripts\activate             # Windows
source .venv/bin/activate          # macOS / Linux
pip install -r requirements.txt
```

1. Open `app/features/hello.py`. It is a finished example of an endpoint.
2. Open your file `app/features/<feature>.py`. The comment at the top explains what to build.
3. In `tests/test_<feature>.py`, **delete the `pytestmark = pytest.mark.skip(...)` line**.
4. Run your tests and watch them fail: `pytest tests/test_<feature>.py -v`
5. Write your code until they all pass. Then run `pytest` to check that everything is still green.
6. Try it for real: run `flask --app app run` and open your endpoint in the browser.

Only change those **2 files**. Don't edit anyone else's files or the shared ones.

## Help

- If you get stuck, ask your team first. Paste the **command** you ran and the **full error**.
- [Learn Git Branching](https://learngitbranching.js.org/): an interactive way to practise branches and merges
- [Pro Git, chapters 2–3](https://git-scm.com/book/en/v2): the basics and branching
- [GitHub: SSH keys](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent)
- [GitHub: Creating a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request)
- [GitHub: Resolving a merge conflict](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-using-the-command-line)
- [Jira: Reference work items in your development work](https://support.atlassian.com/jira-software-cloud/docs/reference-issues-in-your-development-work/)
- [Flask quickstart](https://flask.palletsprojects.com/en/stable/quickstart/) · [pytest getting started](https://docs.pytest.org/en/stable/getting-started.html)
