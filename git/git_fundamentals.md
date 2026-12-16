# Git for SDE Interviews — Complete Guide

> **Scope:** Internals · Branching · Merging · Rebase · Cherry-pick · Stash · Reset vs Revert · Hooks · Common interview scenarios

---

## Table of Contents

1. [Git Internals](#1-git-internals)
2. [Branching](#2-branching)
3. [Merging](#3-merging)
4. [Rebase](#4-rebase)
5. [Cherry-pick](#5-cherry-pick)
6. [Stash](#6-stash)
7. [Reset vs Revert vs Restore](#7-reset-vs-revert-vs-restore)
8. [Git Hooks](#8-git-hooks)
9. [Advanced Commands](#9-advanced-commands)
10. [Common Interview Scenarios](#10-common-interview-scenarios)
11. [Interview Q&A](#11-interview-qa)

---

## 1. Git Internals

### The Object Model

Git stores everything as **objects** in `.git/objects/`. Every object is identified by its SHA-1 hash.

| Object Type | Description |
|---|---|
| **blob** | File content (no filename, no metadata) |
| **tree** | Directory listing (maps names to blobs/trees) |
| **commit** | Snapshot pointer (tree + parent + author + message) |
| **tag** | Named reference to a commit |

```text
Commit Object
├── tree SHA → Tree Object
│   ├── blob SHA → file1.txt content
│   ├── blob SHA → file2.txt content
│   └── tree SHA → subdir/
│       └── blob SHA → subdir/file3.txt
├── parent SHA → previous commit
├── author
├── committer
└── message
```

### The Three Areas

```text
Working Directory  →  Staging Area (Index)  →  Repository (.git)
     (edit)              (git add)               (git commit)
```

### Refs and HEAD

```bash
cat .git/HEAD             # Usually: ref: refs/heads/main
cat .git/refs/heads/main  # SHA of latest commit on main
cat .git/refs/tags/v1.0   # SHA of tagged commit

# HEAD — pointer to current branch (or detached commit)
# Branch — pointer to a commit (moves forward with new commits)
# Tag — fixed pointer to a commit
```

### Inspect Objects

```bash
git cat-file -t <SHA>     # Type of object (blob/tree/commit/tag)
git cat-file -p <SHA>     # Pretty-print object content
git ls-tree HEAD          # List tree of current commit
git log --oneline --graph --all  # Visual commit graph
```

---

## 2. Branching

### Branch Commands

```bash
# Create and switch
git branch feature/login          # Create branch
git checkout feature/login        # Switch to branch
git checkout -b feature/login     # Create + switch (classic)
git switch -c feature/login       # Create + switch (modern)
git switch main                   # Switch to main

# List branches
git branch                        # Local branches
git branch -r                     # Remote branches
git branch -a                     # All branches
git branch -v                     # With last commit info
git branch --merged               # Branches merged into current
git branch --no-merged            # Branches not yet merged

# Delete branches
git branch -d feature/login       # Delete (safe — merged only)
git branch -D feature/login       # Force delete
git push origin --delete feature/login  # Delete remote branch

# Rename
git branch -m old-name new-name   # Rename local branch
git push origin -u new-name       # Push renamed branch
git push origin --delete old-name # Delete old remote branch

# Track remote
git branch --set-upstream-to=origin/main main
git checkout -b feature origin/feature  # Track remote branch
```

### Branching Strategies

#### Git Flow

```text
main          ──●──────────────────────────●── (production)
                 \                        /
develop       ────●──●──●──●──●──●──●──●── (integration)
                   \     /    \     /
feature            ●──●        ●──●
                         \
release                   ●──● (stabilization)
                               \
hotfix                          ●──● (emergency fix)
```

#### Trunk-Based Development (preferred at FAANG)

```text
main          ──●──●──●──●──●──●──●── (always deployable)
                  \  /  \  /
feature flags      ●      ●  (short-lived, < 1 day)
```

---

## 3. Merging

### Merge Types

```bash
# Fast-forward merge (no divergence)
git merge feature/login           # Default: fast-forward if possible

# Three-way merge (creates merge commit)
git merge --no-ff feature/login   # Always create merge commit

# Squash merge (combine all commits into one)
git merge --squash feature/login
git commit -m "Add login feature"

# Abort merge
git merge --abort
```

### Fast-Forward vs Three-Way

```text
Fast-Forward (no merge commit):
main:    A──B
feature:      C──D
Result:  A──B──C──D  (main pointer moves forward)

Three-Way (creates merge commit M):
main:    A──B──────M
feature:      C──D─/
```

### Resolving Conflicts

```bash
# When conflict occurs:
git status                        # See conflicted files
# Edit files — look for conflict markers:
# <<<<<<< HEAD
# your changes
# =======
# their changes
# >>>>>>> feature/login

git add resolved_file.txt         # Mark as resolved
git commit                        # Complete the merge

# Use a merge tool
git mergetool                     # Opens configured tool
git config --global merge.tool vimdiff
```

---

## 4. Rebase

### What is Rebase?

Rebase **replays** your commits on top of another branch, creating new commits with new SHAs. It produces a **linear history**.

```text
Before rebase:
main:    A──B──C
feature:    D──E

After: git rebase main (from feature branch)
main:    A──B──C
feature:         D'──E'  (new commits, new SHAs)
```

### Rebase Commands

```bash
# Basic rebase
git checkout feature
git rebase main                   # Rebase feature onto main

# Interactive rebase (rewrite history)
git rebase -i HEAD~3              # Rewrite last 3 commits
git rebase -i <commit-SHA>        # Rewrite from that commit

# Interactive rebase actions:
# pick   — keep commit as-is
# reword — keep commit, edit message
# edit   — pause to amend commit
# squash — combine with previous commit
# fixup  — like squash, discard message
# drop   — remove commit entirely

# Rebase onto specific commit
git rebase --onto main feature~3 feature  # Rebase last 3 commits of feature onto main

# Abort / continue
git rebase --abort                # Cancel rebase
git rebase --continue             # After resolving conflict
git rebase --skip                 # Skip current conflicting commit
```

### Rebase vs Merge

| Aspect | Merge | Rebase |
|---|---|---|
| History | Preserves all history | Creates linear history |
| Merge commit | Yes (with --no-ff) | No |
| SHA changes | No | Yes (new commits) |
| Conflict resolution | Once | Per commit |
| Use case | Public branches | Local cleanup |
| **Golden rule** | Safe for shared branches | **Never rebase public/shared branches** |

---

## 5. Cherry-pick

Cherry-pick applies a **specific commit** from one branch to another.

```bash
# Apply single commit
git cherry-pick <commit-SHA>

# Apply range of commits
git cherry-pick A..B              # Commits after A up to B
git cherry-pick A^..B             # Including A

# Cherry-pick without committing
git cherry-pick --no-commit <SHA>

# Cherry-pick with custom message
git cherry-pick -e <SHA>          # Opens editor

# Abort / continue
git cherry-pick --abort
git cherry-pick --continue

# Example use case: hotfix on main, apply to release branch
git checkout release/1.0
git cherry-pick abc1234           # Apply hotfix commit
```

---

## 6. Stash

Stash temporarily saves uncommitted changes.

```bash
# Save stash
git stash                         # Stash tracked changes
git stash push -m "WIP: login"    # Named stash
git stash -u                      # Include untracked files
git stash -a                      # Include ignored files too

# List stashes
git stash list
# stash@{0}: WIP on main: abc1234 Add feature
# stash@{1}: WIP on feature: def5678 Fix bug

# Apply stash
git stash pop                     # Apply latest + remove from stash
git stash apply stash@{1}         # Apply specific stash (keep in list)
git stash drop stash@{1}          # Remove specific stash
git stash clear                   # Remove all stashes

# Inspect stash
git stash show                    # Summary of latest stash
git stash show -p stash@{1}       # Full diff of stash

# Create branch from stash
git stash branch feature/wip stash@{0}
```

---

## 7. Reset vs Revert vs Restore

### Reset

Moves the branch pointer backward. **Rewrites history.**

```bash
# Soft reset — move HEAD, keep changes staged
git reset --soft HEAD~1

# Mixed reset (default) — move HEAD, unstage changes
git reset HEAD~1
git reset --mixed HEAD~1

# Hard reset — move HEAD, discard all changes
git reset --hard HEAD~1
git reset --hard origin/main      # Reset to remote state

# Unstage a file (without moving HEAD)
git reset HEAD file.txt           # Classic
git restore --staged file.txt     # Modern equivalent
```

### Revert

Creates a **new commit** that undoes a previous commit. Safe for shared branches.

```bash
git revert <commit-SHA>           # Revert specific commit
git revert HEAD                   # Revert last commit
git revert HEAD~3..HEAD           # Revert last 3 commits
git revert --no-commit <SHA>      # Stage revert without committing
```

### Restore

Restores working tree files (Git 2.23+).

```bash
git restore file.txt              # Discard working directory changes
git restore --staged file.txt     # Unstage file
git restore --source=HEAD~2 file.txt  # Restore from 2 commits ago
```

### Comparison

| Command | Moves HEAD | Changes History | Safe for Shared? |
|---|---|---|---|
| `reset --soft` | Yes | Yes | ❌ No |
| `reset --mixed` | Yes | Yes | ❌ No |
| `reset --hard` | Yes | Yes | ❌ No |
| `revert` | No (new commit) | No | ✅ Yes |
| `restore` | No | No | ✅ Yes |

---

## 8. Git Hooks

Hooks are scripts that run automatically at specific Git events.

### Hook Locations

```text
.git/hooks/
├── pre-commit          # Before commit is created
├── prepare-commit-msg  # Before commit message editor opens
├── commit-msg          # After commit message is entered
├── post-commit         # After commit is created
├── pre-push            # Before push to remote
├── pre-rebase          # Before rebase starts
├── post-merge          # After merge completes
├── post-checkout       # After checkout
└── pre-receive         # Server-side: before refs updated
```

### Example Hooks

```bash
# .git/hooks/pre-commit — run tests before commit
#!/bin/bash
echo "Running tests..."
python -m pytest tests/ -q
if [ $? -ne 0 ]; then
    echo "Tests failed. Commit aborted."
    exit 1
fi

# .git/hooks/commit-msg — enforce commit message format
#!/bin/bash
MSG=$(cat "$1")
PATTERN="^(feat|fix|docs|style|refactor|test|chore)(\(.+\))?: .{1,72}$"
if ! echo "$MSG" | grep -qE "$PATTERN"; then
    echo "Invalid commit message format."
    echo "Expected: type(scope): description"
    exit 1
fi

# Make hooks executable
chmod +x .git/hooks/pre-commit
```

### Sharing Hooks (Husky for Node.js projects)

```bash
# Install husky
npm install --save-dev husky
npx husky init

# .husky/pre-commit
npm test

# .husky/commit-msg
npx --no -- commitlint --edit $1
```

---

## 9. Advanced Commands

### Log and History

```bash
git log --oneline --graph --all --decorate  # Visual graph
git log --author="Alice" --since="2 weeks ago"
git log -p file.txt               # Commits that changed file
git log --follow file.txt         # Follow renames
git log --stat                    # Files changed per commit
git shortlog -sn                  # Commit count by author

# Search commits
git log --grep="fix bug"          # Search commit messages
git log -S "function_name"        # Search code changes (pickaxe)
git log -G "regex_pattern"        # Regex search in diffs
```

### Blame and Bisect

```bash
# Blame — who changed each line
git blame file.txt
git blame -L 10,20 file.txt       # Lines 10-20 only
git blame -w file.txt             # Ignore whitespace

# Bisect — binary search for bug-introducing commit
git bisect start
git bisect bad                    # Current commit is bad
git bisect good v1.0              # v1.0 was good
# Git checks out middle commit — test it
git bisect good                   # or: git bisect bad
# Repeat until Git finds the culprit
git bisect reset                  # End bisect session

# Automated bisect
git bisect run python test.py     # Auto-test each commit
```

### Reflog

```bash
# Reflog — history of HEAD movements (local only, 90-day default)
git reflog
git reflog show feature/login

# Recover lost commits
git checkout -b recovery abc1234  # Create branch at lost commit
git reset --hard HEAD@{3}         # Reset to 3 moves ago
```

### Submodules

```bash
git submodule add https://github.com/org/lib.git libs/lib
git submodule update --init --recursive
git submodule foreach git pull origin main
```

### Worktrees

```bash
# Multiple working directories from one repo
git worktree add ../hotfix hotfix/critical-bug
git worktree list
git worktree remove ../hotfix
```

---

## 10. Common Interview Scenarios

### Scenario 1: Undo last commit (not pushed)

```bash
git reset --soft HEAD~1           # Keep changes staged
git reset HEAD~1                  # Keep changes unstaged
git reset --hard HEAD~1           # Discard changes entirely
```

### Scenario 2: Undo last commit (already pushed)

```bash
git revert HEAD                   # Create undo commit
git push origin main              # Push the revert
# Never force-push to shared branches
```

### Scenario 3: Accidentally committed to main

```bash
git branch feature/my-work        # Save work to new branch
git reset --hard origin/main      # Reset main to remote state
git checkout feature/my-work      # Continue on feature branch
```

### Scenario 4: Merge conflict resolution

```bash
git merge feature/login
# Conflict! Edit files to resolve
git add resolved_file.txt
git commit
# Or abort:
git merge --abort
```

### Scenario 5: Clean up messy local commits before PR

```bash
git rebase -i origin/main         # Interactive rebase
# squash/fixup minor commits
# reword commit messages
# drop unnecessary commits
git push --force-with-lease       # Safe force push (checks remote hasn't changed)
```

### Scenario 6: Apply a hotfix to multiple release branches

```bash
git checkout main
git commit -m "fix: critical security patch"
HOTFIX_SHA=$(git rev-parse HEAD)

git checkout release/2.0
git cherry-pick $HOTFIX_SHA

git checkout release/1.9
git cherry-pick $HOTFIX_SHA
```

### Scenario 7: Find which commit introduced a bug

```bash
git bisect start
git bisect bad HEAD
git bisect good v2.0.0
# Test each checkout, mark good/bad
git bisect reset
```

### Scenario 8: Recover deleted branch

```bash
git reflog | grep "branch-name"   # Find last commit SHA
git checkout -b branch-name <SHA>
```

---

## 11. Interview Q&A

### Q1: What is the difference between `git merge` and `git rebase`?

**Answer:**
- `git merge` integrates changes by creating a **merge commit**, preserving the full history of both branches.
- `git rebase` replays commits on top of another branch, creating a **linear history** with new commit SHAs.
- Use merge for public/shared branches; use rebase for local cleanup before merging.
- **Golden rule:** Never rebase commits that have been pushed to a shared repository.

---

### Q2: What is `git stash` and when would you use it?

**Answer:**
`git stash` temporarily saves uncommitted changes so you can switch branches or pull updates without losing work.

Use cases:
- You're mid-feature and need to switch to fix an urgent bug.
- You want to pull latest changes but have local modifications.
- You want to test something on a clean working directory.

---

### Q3: What is the difference between `git reset` and `git revert`?

**Answer:**
- `git reset` moves the branch pointer backward, effectively **removing commits from history**. Dangerous on shared branches.
- `git revert` creates a **new commit** that undoes the changes of a previous commit. Safe for shared branches because it doesn't rewrite history.

---

### Q4: What is a detached HEAD state?

**Answer:**
Detached HEAD occurs when HEAD points directly to a commit SHA instead of a branch name. This happens when you `git checkout <SHA>` or `git checkout v1.0`.

In this state, new commits won't belong to any branch and can be lost. To save work:
```bash
git branch new-branch-name        # Create branch at current position
git checkout new-branch-name
```

---

### Q5: How does `git cherry-pick` work?

**Answer:**
`git cherry-pick <SHA>` takes the diff introduced by a specific commit and applies it as a new commit on the current branch. The new commit has a different SHA but the same changes.

Use case: A bug fix committed to `main` needs to be applied to a `release/1.x` branch without merging all of `main`.

---

### Q6: What is `git reflog` and when is it useful?

**Answer:**
`git reflog` records every movement of HEAD (commits, checkouts, resets, merges). It's your safety net for recovering "lost" commits.

If you accidentally `git reset --hard` and lose commits, `git reflog` shows the SHA before the reset, allowing recovery.

---

### Q7: Explain the Git object model.

**Answer:**
Git stores data as four types of objects, each identified by SHA-1 hash:
1. **blob** — raw file content
2. **tree** — directory structure (maps names to blobs/trees)
3. **commit** — snapshot (points to tree + parent commit + metadata)
4. **tag** — named reference to a commit

A branch is just a file containing a commit SHA. HEAD is a file pointing to the current branch (or commit in detached state).

---

### Key Interview Points

- Know the **three areas**: working directory, staging area (index), repository.
- Understand `--force` vs `--force-with-lease` (latter is safer — fails if remote has new commits).
- Know `git fetch` (download) vs `git pull` (download + merge).
- Understand **fast-forward** vs **three-way merge**.
- Know how to write good commit messages: `type(scope): description` (Conventional Commits).
- Understand `.gitignore` patterns and when to use `git rm --cached`.
